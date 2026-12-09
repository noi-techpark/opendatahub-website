#!/usr/bin/env python3
# SPDX-FileCopyrightText: NOI Techpark <digital@noi.bz.it>
#
# SPDX-License-Identifier: AGPL-3.0-or-later

"""Resolves the script address and integrity of the web components the site loads at one version.

Usage: resolve-web-components.py <environment> [--config scripts/web-components.json]

Prints `NAME=value` lines (the environment variables the Hugo build reads) on stdout, so a workflow can
append them to $GITHUB_ENV, and says on stderr which version it chose. Each element of the config names,
per environment, its CDN base, the element's uuid in the store and either `latest` (asks the webcomponent
store, at the address given, for the newest published version) or `pinned` (a version, address and
integrity committed in the config). `latest` is refused for production.

The address must be exactly `<cdn>/dist/<uuid>/<version>/<file>`, so the store never chooses the host, and
the file at that address must hash to the integrity. Any failure exits non-zero: there is no fallback to
another environment's version. Store and CDN addresses must be https; the tests alone may lift that through
the `allow_http` parameter of `main`, which the command line never sets.
"""

import argparse
import base64
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_CONFIG = Path(__file__).resolve().parent / "web-components.json"
TIMEOUT_SECONDS = 30
CHUNK_BYTES = 1 << 16
INTEGRITY = re.compile(r"sha384-[A-Za-z0-9+/]{64}")
VERSION = re.compile(r"[A-Za-z0-9._-]+")
FILE_NAME = re.compile(r"[A-Za-z0-9._-]+")
UUID = re.compile(r"[A-Za-z0-9-]+")
URL_CHARACTERS = re.compile(r"[A-Za-z0-9._~:/%+-]+")
ENV_NAME = re.compile(r"[A-Z][A-Z0-9_]*")


class ResolveError(Exception):
    pass


def text(container, key, where, pattern=None):
    """The string `key` of a mapping, optionally fully matching `pattern`."""
    if not isinstance(container, dict):
        raise ResolveError("%s: expected an object" % where)
    value = container.get(key)
    if not isinstance(value, str) or not value:
        raise ResolveError("%s: %s is missing or not a string" % (where, key))
    if pattern is not None and not pattern.fullmatch(value):
        raise ResolveError("%s: %s has an unexpected form (%r)" % (where, key, value))
    return value


def https_address(container, key, where, allow_http):
    value = text(container, key, where, URL_CHARACTERS).rstrip("/")
    allowed = ("https://", "http://") if allow_http else ("https://",)
    if not value.startswith(allowed):
        raise ResolveError("%s: %s must be an https address (%r)" % (where, key, value))
    return value


class HttpsOnlyRedirects(urllib.request.HTTPRedirectHandler):
    def __init__(self, allow_http):
        self.allow_http = allow_http

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith("https://") and not (self.allow_http and newurl.startswith("http://")):
            raise ResolveError("redirect to a non-https address %s from %s" % (newurl, req.full_url))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Client:
    def __init__(self, allow_http):
        self.opener = urllib.request.build_opener(HttpsOnlyRedirects(allow_http))

    def open(self, url, accept):
        request = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "opendatahub-website-build"})
        try:
            response = self.opener.open(request, timeout=TIMEOUT_SECONDS)
        except (urllib.error.URLError, OSError) as error:
            raise ResolveError("no answer from %s: %s" % (url, error)) from error
        if response.status != 200:
            response.close()
            raise ResolveError("%s answered %s, not 200" % (url, response.status))
        return response

    def json(self, url):
        with self.open(url, "application/json") as response:
            try:
                return json.load(response)
            except (ValueError, OSError) as error:
                raise ResolveError("%s did not answer JSON: %s" % (url, error)) from error

    def integrity_of(self, url):
        digest = hashlib.sha384()
        with self.open(url, "*/*") as response:
            try:
                for chunk in iter(lambda: response.read(CHUNK_BYTES), b""):
                    digest.update(chunk)
            except OSError as error:
                raise ResolveError("reading %s failed: %s" % (url, error)) from error
        return "sha384-" + base64.b64encode(digest.digest()).decode()


def latest_from_store(client, store, uuid, file, where):
    descriptor = client.json("%s/webcomponent/%s/descriptor" % (store, uuid))
    if not isinstance(descriptor, dict):
        raise ResolveError("%s: the descriptor is not an object" % where)
    if descriptor.get("uuid") != uuid:
        raise ResolveError("%s: the descriptor is of %r, not of %s" % (where, descriptor.get("uuid"), uuid))
    version = text(descriptor, "versionTag", where, VERSION)
    scripts = descriptor.get("scripts")
    if not isinstance(scripts, list):
        raise ResolveError("%s: the descriptor has no scripts list" % where)
    for script in scripts:
        if isinstance(script, dict) and script.get("file") == file:
            return version, text(script, "url", where, URL_CHARACTERS), text(script, "integrity", where, INTEGRITY)
    raise ResolveError("%s: the descriptor has no script %s" % (where, file))


def pinned_in_config(pinned, where):
    return (
        text(pinned, "version", where, VERSION),
        text(pinned, "url", where, URL_CHARACTERS),
        text(pinned, "integrity", where, INTEGRITY),
    )


def resolve_element(client, name, element, environment, allow_http):
    where = "%s/%s" % (name, environment)
    file = text(element, "file", name, FILE_NAME)
    env = element.get("env")
    url_variable = text(env, "url", name, ENV_NAME)
    integrity_variable = text(env, "integrity", name, ENV_NAME)
    environments = element.get("environments")
    if not isinstance(environments, dict) or environment not in environments:
        raise ResolveError("%s: no entry for environment %s" % (name, environment))
    entry = environments[environment]
    if entry is None:
        print("%s: not published in %s" % (name, environment), file=sys.stderr)
        return {}
    if not isinstance(entry, dict):
        raise ResolveError("%s: expected an object or null" % where)
    kinds = [kind for kind in ("latest", "pinned") if kind in entry]
    if len(kinds) != 1:
        raise ResolveError("%s: exactly one of latest and pinned is required" % where)
    kind = kinds[0]
    if kind == "latest" and environment == "production":
        raise ResolveError("%s: production is pinned, not latest" % where)
    cdn = https_address(entry, "cdn", where, allow_http)
    uuid = text(entry, "uuid", where, UUID)
    if kind == "latest":
        store = https_address(entry["latest"], "store", where, allow_http)
        version, url, integrity = latest_from_store(client, store, uuid, file, where)
    else:
        version, url, integrity = pinned_in_config(entry["pinned"], where)
    expected = "%s/dist/%s/%s/%s" % (cdn, uuid, version, file)
    if url != expected:
        raise ResolveError("%s: the address %r is not %s" % (where, url, expected))
    actual = client.integrity_of(url)
    if actual != integrity:
        raise ResolveError("%s: %s hashes to %s, not to the integrity %s" % (where, url, actual, integrity))
    print("%s: %s version %s, %s, %s" % (name, kind, version, url, integrity), file=sys.stderr)
    return {url_variable: url, integrity_variable: integrity}


def main(argv, allow_http=False):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("environment")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    args = parser.parse_args(argv)
    client = Client(allow_http)
    variables = {}
    try:
        config = json.loads(args.config.read_text())
        elements = config.get("elements") if isinstance(config, dict) else None
        if not isinstance(elements, dict):
            raise ResolveError("the config has no elements object")
        for name, element in elements.items():
            variables.update(resolve_element(client, name, element, args.environment, allow_http))
    except (ResolveError, OSError, ValueError) as error:
        print("resolve-web-components: %s" % (error,), file=sys.stderr)
        return 1
    for key, value in variables.items():
        print("%s=%s" % (key, value))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
