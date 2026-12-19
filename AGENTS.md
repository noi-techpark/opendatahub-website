<!--
SPDX-FileCopyrightText: NOI Techpark <digital@noi.bz.it>

SPDX-License-Identifier: CC0-1.0
-->

# Instructions for AI coding agents

Static website built with [Hugo](https://gohugo.io/). CI builds with the Hugo packaged for
Ubuntu 22.04 (**0.92**): do not use template functions introduced later.

Run locally with `hugo server -s src`, build with `hugo -s src -d ../target`.

## Rules

1. **Content lives in YAML, never in templates.** Texts, links, labels and lists go in
   `src/content/**/_index.md` front matter, `src/data/*.yml` or `src/config/_default/config.yml`.
   A template must not contain a visible word.
2. **Pages are lists of sections.** To change a page, edit its `sections`. Read
   [docs/components.md](docs/components.md) first: it lists every section, its fields and its
   limits (number of buttons, cards, text length). Respect those limits.
3. **Reuse before creating.** Use an existing section from `partials/sections` and existing
   components from `partials/components`. Add a new partial only when no combination of the
   existing ones fits, keep it generic, and document it in `docs/components.md`.
4. **Repeated elements are lists.** Never copy markup to add an item: add an entry to the
   YAML list the partial ranges over.
5. **Styles** go in `src/themes/odh-fbe/static/css/odh.css`, using the `--odh-*` variables and
   the `odh-` class prefix. No inline styles, no `<style>` blocks in templates.
6. **Scripts** go in `src/themes/odh-fbe/static/js/main.js` and attach through `data-*`
   attributes.
7. Do not add or remove buttons, sections or links that were not asked for.
8. Every new file needs an SPDX header (see neighbouring files) or an entry in `REUSE.toml`;
   CI runs the REUSE check.

## Where things are

| What | Where |
| --- | --- |
| Page content | `src/content/<page>/_index.md`, or `src/data/<name>.yml` when the page sets `data:` |
| Events | `src/data/events.yml` |
| Organisations and logos | `src/data/community.yml` |
| Menus, footer, interface labels | `src/config/_default/config.yml` |
| Sections and components | `src/themes/odh-fbe/layouts/partials/` |
| Page layouts | `src/themes/odh-fbe/layouts/_default/`, `use-cases/single.html` |
