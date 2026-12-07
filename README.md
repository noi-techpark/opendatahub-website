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
- [How the website is built](#how-the-website-is-built)
- [Repository structure](#repository-structure)
- [Where to make a change](#where-to-make-a-change)
- [Rules](#rules)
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

## How the website is built

The website has three layers, and a change belongs to exactly one of them:

| Layer | What it is | Where |
| --- | --- | --- |
| **Content** | Every text, link, label and list, written in YAML | `src/content`, `src/data`, `src/config` |
| **Sections** | The blocks a page is made of (hero, card grid, programme, …) | `src/themes/odh-fbe/layouts/partials/sections` |
| **Components** | The pieces sections are built from (button, card, image, …) | `src/themes/odh-fbe/layouts/partials/components` |

A page is a list of sections. Each entry names the partial that renders it and gives its content:

```yml
sections:
  - partial: hero.html
    title: "Grow your business with data."
  - partial: card-grid.html
    theme: dark
    items: [...]
```

Every page goes through the same path:

```text
src/content/<page>/_index.md         front matter: `sections`, or `data: <name>` to read
        │                            them from src/data/<name>.yml
        ▼
layouts/_default/list.html, single.html  →  partials/page.html  →  partials/sections.html
        │                            wraps each section (id, dark theme, divider, header)
        ▼
partials/sections/<name>.html        the section, built from partials/components/*.html
```

There is one layout for all pages, so a page never needs its own template. The exceptions are:

- **Use cases** (`src/content/use-cases/*.md`) have their own layout, `layouts/use-cases/single.html`.
  Their front matter has `short` (teaser shown in lists), `start` (opener of the page) and
  `paragraphs` (the sections of the page).
- **Pages written in plain Markdown** (no `sections`) are rendered as a title followed by their content.

Sections, their fields and their limits are documented in [docs/components.md](docs/components.md).

## Repository structure

```text
.
├── AGENTS.md                  rules for AI coding agents (same rules as below)
├── docs/components.md         reference of every section: fields and limits
├── REUSE.toml                 licences of the files that cannot carry an SPDX header
├── docker/, docker-compose.yml
├── .github/workflows/         CI: REUSE check, build, deployment
└── src/                       the Hugo project
    ├── config/
    │   ├── _default/config.yml    menus, footer, interface labels, web components, scripts
    │   ├── testing/params.yml     values that differ on the testing environment
    │   └── production/params.yml  values that differ in production
    ├── content/               one folder per page, `_index.md` holds its front matter
    │   ├── events/<name>/     pages of the single events
    │   └── use-cases/*.md     one file per use case
    ├── data/                  content shared between pages or too long for the front matter
    │   ├── events.yml         all the events
    │   ├── community.yml      organisations, logos, team
    │   ├── videos.yml         video library
    │   └── home.yml, about_us.yml, …   sections of the pages that set `data:`
    ├── static/                images (`img/`) and icons (`icon/`) used by the content
    └── themes/odh-fbe/
        ├── layouts/
        │   ├── _default/      baseof.html (page skeleton), list.html, single.html
        │   ├── use-cases/     single.html, layout of a use case
        │   ├── partials/
        │   │   ├── sections/      one file per section
        │   │   ├── components/    building blocks of the sections
        │   │   ├── functions/     helpers that return a value instead of markup
        │   │   ├── sections.html  renders a list of sections
        │   │   ├── page.html      finds the sections of a page
        │   │   └── header.html, nav.html, footer.html, …
        │   └── shortcodes/
        └── static/
            ├── css/odh.css    all the styles of the website
            ├── js/main.js     all the scripts of the website
            └── css/bootstrap-v5.css, js/bootstrap-v5.bundle.min.js, fonts/   vendored, do not edit
```

## Where to make a change

| I want to… | Edit |
| --- | --- |
| Change a text, link, image or button of a page | `src/content/<page>/_index.md`, or `src/data/<name>.yml` when the page sets `data: <name>` |
| Add, remove or reorder the blocks of a page | the `sections` list of that page |
| Add or edit an event | `src/data/events.yml` (see [Events](#events)) |
| Add an organisation or a logo | `src/data/community.yml` |
| Add a use case | a new file in `src/content/use-cases` (see [Use cases](#use-cases)) |
| Add a video to the library | `src/data/videos.yml` |
| Change the menu, the footer or an interface label | `src/config/_default/config.yml` (`menu`, `params.footer`, `params.labels`) |
| Add an image | `src/static/img/<area>/`, then reference it as `/img/<area>/<file>` |
| Change how a section looks | `src/themes/odh-fbe/static/css/odh.css` |
| Change the markup or the fields of a section | `partials/sections/<name>.html`, and update `docs/components.md` |
| Change a behaviour (filters, carousels, modals) | `src/themes/odh-fbe/static/js/main.js` |
| Create a new page | `src/content/<page>/_index.md` with a `sections` list; no template is needed |

## Rules

These keep the website editable without knowing Hugo, and consistent across pages.

1. **Content lives in YAML, never in templates.** A template must not contain a visible word:
   texts, links and labels come from the front matter, `src/data` or `config.yml`. This way an
   editor changes one YAML value and never has to read a template.
2. **Pages are lists of sections.** To change a page, edit its `sections`. Do not write markup
   for a single page.
3. **Respect the limits in [docs/components.md](docs/components.md)** (number of buttons, cards,
   text length). They are what the layout was designed for: beyond them the build still passes,
   but the page loses its alignment on some screen sizes.
4. **Reuse before creating.** Use an existing section and existing components. Add a new partial
   only when no combination of the existing ones fits; keep it generic (no page-specific names or
   texts) and document it in `docs/components.md`.
5. **Repeated elements are lists.** To add an item, add an entry to the YAML list the partial
   ranges over. Never copy markup.
6. **Styles** go in `odh.css`, using the `--odh-*` variables (colours, spacing, font) and the
   `odh-` class prefix. No inline styles and no `<style>` blocks in templates.
7. **Scripts** go in `main.js` and attach to the markup through `data-*` attributes.
8. **Hugo 0.92.** CI builds with the Hugo packaged for Ubuntu 22.04: do not use template
   functions introduced in later versions, even if they work on a newer local Hugo.
9. **REUSE.** Every new file needs an SPDX header (copy it from a neighbouring file) or an entry
   in `REUSE.toml`; CI fails otherwise.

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
