<!--
SPDX-FileCopyrightText: NOI Techpark <digital@noi.bz.it>

SPDX-License-Identifier: CC0-1.0
-->

# Open Data Hub Website

Repository for the [Open Data Hub](https://opendatahub.com/) website created with [Hugo](https://gohugo.io/).

[![REUSE Compliance](https://github.com/noi-techpark/opendatahub-website/actions/workflows/reuse.yml/badge.svg)](https://github.com/noi-techpark/odh-docs/wiki/REUSE#badges)
[![CI/CD](https://github.com/noi-techpark/opendatahub-website/actions/workflows/main.yml/badge.svg)](https://github.com/noi-techpark/opendatahub-website/actions/workflows/main.yml)

## Table of contents

- [Gettings started](#getting-started)
- [Deployment](#deployment)
- [Add content](#add-content)
- [Add Web Components](#add-web-components)
- [Docker environment](#docker-environment)
- [Information](#information)

## Getting started

These instructions will get you a copy of the project up and running
on your local machine for development and testing purposes.

### Prerequisites

To build the project, the following prerequisites must be met:

- [Hugo](https://gohugo.io/)

If you don't want to install all prerequisites directly on your machine and instead use a Docker environment with all prerequisites already installed and configured, you can check out the [Docker environment](#docker-environment) section.

### Source code

Get a copy of the repository:

```bash
git clone git@github.com:noi-techpark/opendatahub-website.git
```

Change directory:

```bash
cd opendatahub-website
```

### Development

To start a local webserver that serves the project, simply run the following command:

```bash
hugo server -s src
```

The website will be available at [http://127.0.0.1:1313](http://127.0.0.1:1313). It also recompiles automatically if you make any change to the source code.

## Docker environment

For the project, a Docker environment is already prepared and ready to use with all the necessary prerequisites.

These Docker containers are the same as used by the continuous integration servers.

### Installation

Install [Docker](https://docs.docker.com/install/) (with Docker Compose) locally on your machine.

### Start and stop the containers

Before you start working, start the Docker containers:

```bash
docker-compose up --build --detach
```

The website will be available at [http://127.0.0.1:1313](http://127.0.0.1:1313). It also recompiles automatically if you make any changes to the source code.

After finishing work, you can stop the Docker containers:

```bash
docker-compose stop
```

## Deployment

To deploy the website, simply run the command `hugo -s src -d ../target` from the root folder of the project. The final version of the website will then be generated inside the `target` folder.

## Add content

Content never requires touching a template. Every page is a list of **sections** written in YAML;
each section names the partial that renders it. The full reference of sections, their fields and
their limits is in [docs/components.md](docs/components.md).

- Page content: `src/content/<page>/_index.md` (front matter `sections:`), or `src/data/<name>.yml`
  when the front matter sets `data: <name>` (home, about, lifecycle management).
- Navigation, footer and interface labels: `src/config/_default/config.yml`.

### Use cases

Create a `.md` file in `src/content/use-cases`:

```yml
---
use_case_tags: ["mobility"]   # used by the filter of the list
short:                        # teaser shown in lists
  subtitle: "Organisation"
  title: "Title"
  description: "Two or three sentences."
  img_back: "/img/use-cases/example.jpg"
  img_back_alt: "Alternative text"
  weight: 30                  # higher = shown first
start:                        # opener of the page
  description: "Organisation"
  title: "Title"
  subtitle: "Introduction"
  img_back: "/img/use-cases/example.jpg"   # or video: "https://player.vimeo.com/video/..."
paragraphs:                   # sections of the page, see docs/components.md
  - partial: media-text.html
    title: "..."
    description: "..."
    img_back: "..."
  - partial: quote.html
    description: "..."
    title: "Name"
    subtitle: "Role"
---
```

### Events

Every event is one entry of `events` in [events.yml](src/data/events.yml):

```yml
- title: Open Data Hub Day 2027
  type: conference            # conference | hackathon | meetup | workshop (see `types`)
  subtitle: One sentence.
  img: /img/events/example.jpg
  day: "2027-05-13"
  end_day: "2027-05-14"       # optional
  time: "08:30 - 17:00"
  location: "NOI Techpark"
  buttons:                    # max 2
    - btn_label: More info
      btn_link: /events/day27
```

The events page lists upcoming events first; past ones appear with "Show past events".
The home page shows the next event only while it is upcoming or taking place today: nothing
has to be changed by hand when an event is over.

For an event with its own page, create `src/content/events/<name>/_index.md` whose `url`
matches the first button of the event, and describe it with sections (`event-hero.html`,
`program.html`, `link-list.html`, …). Use `odhday26` as a reference. Pages that share
`event_series` are linked to each other as editions.

### Videos

The video library is built from [videos.yml](src/data/videos.yml): `sections` is a list of groups
(`title`, `initially_expanded`, `videos`), each video has `title`, `subtitle`, `description`,
`video` and optionally `btn_label`, `btn_link`, `target_blank`.

### Social cards

Set `images: ["/img/..."]` in the front matter of a page (recommended 1200x630). Without it the
Open Data Hub logo is used.

## Add Web Components

1. Add the component under `params.web_components` in `src/config/_default/config.yml`
   (`tag_name`, `uuid`, `script_name`, `attributes`), and again in `src/config/testing/params.yml`
   and `src/config/production/params.yml` (the uuid differs between testing and production).
2. Add a section to the page:

```yml
- partial: web-component.html
  component: example_web_component
```

An entry may also set `module: true`, which loads the script with `type="module"`; `script_url`, the full
address of the script, in place of `<wcs_cdn_base>/dist/<uuid>/<script_name>`, or `script_url_env`, the
`HUGO_`-prefixed environment variable that holds it; and `integrity`, or `integrity_env`, its `sha384-…`
hash, which also sets `crossorigin="anonymous"`. While no address is known the component is not drawn.

### Catalog search on the home page

The hero of the home page names `opener: search_box`: when the entry `search_box` (the catalog search
element `<odh-search>`) has a script address, the element opens the page with the hero's image as its
background (its `background-image`) and the hero follows it without the image, on black. The `local` and
`testing` environments set the entry, with its address in `HUGO_SEARCH_ELEMENT_URL` and its hash in
`HUGO_SEARCH_ELEMENT_INTEGRITY`; production has none and opens with the hero. The testing entry sends
visitors to the new discovery, `https://discovery-v2.opendatahub.testingmachine.eu`, counts the datasets of
`https://catalog.opendatahub.testingmachine.eu` and shows the buttons Datasets and Share data (secondary)
and Sign up (primary, discovery's `/register`).

The `local` environment is the one of the
[local ecosystem](https://github.com/noi-techpark/opendatahub-platform/tree/main/deploy/local), which builds
this site, publishes the element to its webcomponent store and serves the result at
`http://website.localhost:8800`; elsewhere, run `HUGO_SEARCH_ELEMENT_URL=<address> hugo server -s src --environment local`.

### Versions of the web components from the store

The elements that are loaded at one version (today `search_box`) are declared in
[`scripts/web-components.json`](scripts/web-components.json): per element its file name, the two variables
that carry its address and integrity to Hugo, and per environment `null` (no such element there) or an
object with the `cdn` base, the element's `uuid` and either `latest` (`store`: the store's API address) or
`pinned` (`version`, `url`, `integrity`). `scripts/resolve-web-components.py <environment>` reads it, prints
the variables as `NAME=value` and says on stderr which version it chose; the `deploy-test` and `deploy-prod`
jobs append its output to `$GITHUB_ENV` before the Hugo build. No repository variable is involved. For
`latest` and `pinned` alike the address must be exactly `<cdn>/dist/<uuid>/<version>/<file>`, so the store
never chooses the host, and the resolver downloads the file and checks that it hashes to the integrity.
Store and CDN addresses must be https.

- **Testing follows the latest published build.** Each deploy asks the test store for
  `GET <store>/webcomponent/<uuid>/descriptor`, the descriptor of the newest version, and takes the address
  and the `sha384-…` integrity of the entry of `scripts` whose `file` is the element's. A store that does not
  answer, a descriptor of another component, without that script or without an integrity, or a file that
  does not hash to it fails the deploy: there is no fallback to
  an older or to the production version. A release in the store therefore reaches the test site with the next
  deploy of `main` or `feat/search-element`; to pick it up sooner, re-run the job.
- **Production is pinned.** `latest` is refused for it. To move it, copy `versionTag`, `scripts[].url` and
  `scripts[].integrity` of the version from the production store's descriptor
  (`GET <store>/webcomponent/<uuid>/descriptor/<versionTag>`) into the element's `production` entry as
  `"pinned": {"version": …, "url": …, "integrity": …}` (with the production `cdn` and `uuid` beside it), and, for a first pin, add the element to
  `src/config/production/params.yml` with `script_url_env` and `integrity_env` as in the testing entry; the
  change is a reviewed commit. Production has no pin yet, so its home page opens with the hero.
- To see what test would use now: `python3 scripts/resolve-web-components.py testing`. The resolver's tests
  run in CI: `python3 -m unittest scripts/test_resolve_web_components.py`.

## Information

### Support

For support, please contact [help@opendatahub.com](mailto:help@opendatahub.com).

### Contributing

If you'd like to contribute, please follow the following instructions:

- Fork the repository.

- Checkout a topic branch from the `main` branch.

- Make sure the tests are passing.

- Create a pull request against the `main` branch.

### Documentation

More documentation can be found at [https://opendatahub.readthedocs.io/en/latest/index.html](https://opendatahub.readthedocs.io/en/latest/index.html).

### Boilerplate

The project uses this boilerplate: [https://github.com/noi-techpark/hugo-boilerplate](https://github.com/noi-techpark/hugo-boilerplate).

### License

The code in this project is licensed under the Mozilla Public License 2.0 license.
See the LICENSE.md file for more information.

### REUSE

This project is [REUSE](https://reuse.software) compliant, more information about the usage of REUSE in NOI Techpark repositories can be found [here](https://github.com/noi-techpark/odh-docs/wiki/Guidelines-for-developers-and-licenses#guidelines-for-contributors-and-new-developers).

Since the CI for this project checks for REUSE compliance you might find it useful to use a pre-commit hook checking for REUSE compliance locally. The [pre-commit-config](.pre-commit-config.yaml) file in the repository root is already configured to check for REUSE compliance with help of the [pre-commit](https://pre-commit.com) tool.

Install the tool by running:

```bash
pip install pre-commit
```

Then install the pre-commit hook via the config file by running:

```bash
pre-commit install
```
