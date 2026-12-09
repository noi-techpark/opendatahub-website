# SPDX-FileCopyrightText: NOI Techpark <digital@noi.bz.it>
#
# SPDX-License-Identifier: AGPL-3.0-or-later

import base64
import contextlib
import hashlib
import http.server
import importlib.util
import io
import json
import tempfile
import threading
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "resolve-web-components.py"
spec = importlib.util.spec_from_file_location("resolve_web_components", SCRIPT)
resolver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resolver)

UUID = "11111111-2222-3333-4444-555555555555"
VERSION = "abc12345"
SCRIPT_BODY = b"console.log('element');\n"


def integrity_of(body):
    return "sha384-" + base64.b64encode(hashlib.sha384(body).digest()).decode()


GOOD = integrity_of(SCRIPT_BODY)
OTHER = integrity_of(b"another file")


class Server:
    """A webcomponent store and CDN in one: serves `routes`, path to (status, body bytes)."""

    def __init__(self, routes):
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                outer.paths.append(self.path)
                status, body = outer.routes.get(self.path, (404, b""))
                self.send_response(status)
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.routes = routes
        self.paths = []
        self.server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        self.url = "http://127.0.0.1:%d" % self.server.server_port

    def __enter__(self):
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *exc):
        self.server.shutdown()
        self.server.server_close()

    def script_path(self, version=VERSION):
        return "/dist/%s/%s/el.js" % (UUID, version)

    def descriptor(self, **changes):
        script = {"file": "el.js", "url": self.url + self.script_path(), "integrity": GOOD}
        body = {"uuid": UUID, "versionTag": VERSION, "scripts": [script]}
        body.update(changes)
        return (200, json.dumps(body).encode())

    def serve(self, descriptor=None):
        self.routes["/webcomponent/%s/descriptor" % UUID] = descriptor or self.descriptor()
        self.routes[self.script_path()] = (200, SCRIPT_BODY)
        return self


def run(config, environment, allow_http=True):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "web-components.json"
        path.write_text(json.dumps(config))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = resolver.main([environment, "--config", str(path)], allow_http=allow_http)
        return code, out.getvalue(), err.getvalue()


def config(entry, environment="testing"):
    return {
        "elements": {
            "el": {"file": "el.js", "env": {"url": "EL_URL", "integrity": "EL_INTEGRITY"}, "environments": {environment: entry}}
        }
    }


def latest(server, **changes):
    entry = {"cdn": server.url, "uuid": UUID, "latest": {"store": server.url}}
    entry.update(changes)
    return config(entry)


def pinned(server, environment="production", **changes):
    pin = {"version": VERSION, "url": server.url + server.script_path(), "integrity": GOOD}
    pin.update(changes)
    return config({"cdn": server.url, "uuid": UUID, "pinned": pin}, environment)


class Rejected(unittest.TestCase):
    def assertRejected(self, result, message):
        code, out, err = result
        self.assertEqual((code, out), (1, ""), err)
        self.assertIn(message, err)
        self.assertNotIn("Traceback", err)


class Latest(Rejected):
    def test_resolves_version_address_and_integrity_from_the_store(self):
        with Server({}).serve() as server:
            code, out, err = run(latest(server), "testing")
            self.assertEqual(server.paths, ["/webcomponent/%s/descriptor" % UUID, server.script_path()])
            self.assertEqual(code, 0, err)
            self.assertEqual(out.splitlines(), ["EL_URL=%s%s" % (server.url, server.script_path()), "EL_INTEGRITY=" + GOOD])
            self.assertIn("latest version abc12345", err)

    def test_missing_integrity(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": server.url + server.script_path()}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "integrity is missing")

    def test_malformed_integrity(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": server.url + server.script_path(), "integrity": "sha384-short"}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "integrity has an unexpected form")

    def test_integrity_with_a_trailing_newline(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": server.url + server.script_path(), "integrity": GOOD + "\n"}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "integrity has an unexpected form")

    def test_newline_in_the_address(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": server.url + server.script_path() + "\nX=1", "integrity": GOOD}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "url has an unexpected form")

    def test_address_on_a_foreign_host(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": "https://evil.example/dist/%s/%s/el.js" % (UUID, VERSION), "integrity": GOOD}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "is not %s/dist/" % server.url)

    def test_address_of_another_version(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": server.url + server.script_path("ffffffff"), "integrity": GOOD}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "is not")

    def test_missing_version_tag(self):
        with Server({}) as server:
            body = json.loads(server.descriptor()[1])
            del body["versionTag"]
            server.serve((200, json.dumps(body).encode()))
            self.assertRejected(run(latest(server), "testing"), "versionTag is missing")

    def test_version_tag_with_unexpected_characters(self):
        with Server({}).serve(None) as server:
            server.serve(server.descriptor(versionTag="../x"))
            self.assertRejected(run(latest(server), "testing"), "versionTag has an unexpected form")

    def test_wrong_typed_fields(self):
        for changes in ({"versionTag": 5}, {"scripts": "el.js"}, {"scripts": [None]}):
            with Server({}) as server:
                server.serve(server.descriptor(**changes))
                self.assertRejected(run(latest(server), "testing"), "")

    def test_descriptor_that_is_not_an_object(self):
        with Server({}).serve((200, b"[1]")) as server:
            self.assertRejected(run(latest(server), "testing"), "not an object")

    def test_body_that_is_not_json(self):
        with Server({}).serve((200, b"<html>")) as server:
            self.assertRejected(run(latest(server), "testing"), "did not answer JSON")

    def test_uuid_of_another_component(self):
        with Server({}) as server:
            server.serve(server.descriptor(uuid="99999999-2222-3333-4444-555555555555"))
            self.assertRejected(run(latest(server), "testing"), "is of '99999999")

    def test_integrity_that_does_not_match_the_file(self):
        with Server({}) as server:
            script = {"file": "el.js", "url": server.url + server.script_path(), "integrity": OTHER}
            server.serve(server.descriptor(scripts=[script]))
            self.assertRejected(run(latest(server), "testing"), "hashes to")

    def test_file_that_is_not_served(self):
        with Server({}).serve() as server:
            del server.routes[server.script_path()]
            self.assertRejected(run(latest(server), "testing"), "no answer from")

    def test_store_error(self):
        with Server({"/webcomponent/%s/descriptor" % UUID: (500, b"")}) as server:
            self.assertRejected(run(latest(server), "testing"), "no answer from")

    def test_unreachable_store(self):
        entry = {"cdn": "http://127.0.0.1:1", "uuid": UUID, "latest": {"store": "http://127.0.0.1:1"}}
        self.assertRejected(run(config(entry), "testing"), "no answer from")

    def test_refused_for_production(self):
        with Server({}).serve() as server:
            self.assertRejected(run(config({"cdn": server.url, "uuid": UUID, "latest": {"store": server.url}}, "production"), "production"), "production is pinned")


class Pinned(Rejected):
    def test_used_as_committed_when_the_file_matches(self):
        with Server({}).serve() as server:
            code, out, err = run(pinned(server), "production")
            self.assertEqual(code, 0, err)
            self.assertEqual(out.splitlines(), ["EL_URL=%s%s" % (server.url, server.script_path()), "EL_INTEGRITY=" + GOOD])

    def test_integrity_that_does_not_match_the_file(self):
        with Server({}).serve() as server:
            self.assertRejected(run(pinned(server, integrity=OTHER), "production"), "hashes to")

    def test_address_of_another_version(self):
        with Server({}).serve() as server:
            self.assertRejected(run(pinned(server, version="ffffffff"), "production"), "is not")

    def test_address_on_a_foreign_host(self):
        with Server({}).serve() as server:
            self.assertRejected(run(pinned(server, url="https://evil.example/dist/%s/%s/el.js" % (UUID, VERSION)), "production"), "is not")

    def test_version_with_unexpected_characters(self):
        with Server({}).serve() as server:
            self.assertRejected(run(pinned(server, version="1 2"), "production"), "version has an unexpected form")

    def test_malformed_integrity(self):
        with Server({}).serve() as server:
            self.assertRejected(run(pinned(server, integrity="md5-x"), "production"), "integrity has an unexpected form")

    def test_wrong_typed_fields(self):
        with Server({}).serve() as server:
            self.assertRejected(run(pinned(server, version=3), "production"), "version is missing or not a string")


class ConfigShape(Rejected):
    def test_entry_with_both_latest_and_pinned(self):
        with Server({}).serve() as server:
            entry = {"cdn": server.url, "uuid": UUID, "latest": {"store": server.url}, "pinned": {}}
            self.assertRejected(run(config(entry), "testing"), "exactly one of latest and pinned")

    def test_entry_with_neither(self):
        self.assertRejected(run(config({"cdn": "https://cdn.example", "uuid": UUID}), "testing"), "exactly one of latest and pinned")

    def test_http_addresses_are_refused_on_the_command_line(self):
        with Server({}).serve() as server:
            self.assertRejected(run(latest(server), "testing", allow_http=False), "must be an https address")

    def test_store_over_http_is_refused(self):
        entry = {"cdn": "https://cdn.example", "uuid": UUID, "latest": {"store": "http://store.example"}}
        self.assertRejected(run(config(entry), "testing", allow_http=False), "must be an https address")

    def test_redirect_to_http_is_refused(self):
        handler = resolver.HttpsOnlyRedirects(allow_http=False)
        request = resolver.urllib.request.Request("https://store.example/a")
        with self.assertRaises(resolver.ResolveError):
            handler.redirect_request(request, None, 302, "Found", {}, "http://store.example/b")

    def test_environment_without_a_version_prints_nothing(self):
        self.assertEqual(run(config(None, "production"), "production")[:2], (0, ""))

    def test_environment_not_in_the_config(self):
        self.assertRejected(run(config(None, "production"), "staging"), "no entry for environment staging")

    def test_config_that_is_not_an_object(self):
        self.assertRejected(run([], "testing"), "no elements object")

    def test_committed_config_resolves_offline_for_production(self):
        committed = json.loads((SCRIPT.parent / "web-components.json").read_text())
        self.assertEqual(run(committed, "production", allow_http=False)[0], 0)


if __name__ == "__main__":
    unittest.main()
