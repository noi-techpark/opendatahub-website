<!--
SPDX-FileCopyrightText: NOI Techpark <digital@noi.bz.it>

SPDX-License-Identifier: CC0-1.0
-->

# Component reference

Every page of the website is a list of **sections**. A section is one YAML entry that names
the partial rendering it (`src/themes/odh-fbe/layouts/partials/sections/<name>.html`) and
provides its content. Sections are built from smaller **components**
(`partials/components`), which are never referenced from content directly.

```yml
sections:
  - partial: hero.html
    eyebrow: Services
    title: "Grow your business with data."
  - partial: card-grid.html
    theme: dark
    header:
      eyebrow: Tools
      title: "Build with Open Data Hub."
    columns: 4
    items: [...]
```

The limits below are what the layout was designed for. Staying within them keeps the page
aligned on every screen size; going beyond does not break the build but degrades the layout.
Only the number of buttons is enforced by the templates.

## Options available on every section

| Field | Values | Notes |
| --- | --- | --- |
| `partial` | file name in `partials/sections` | required |
| `identifier` | text | becomes the `id`, used by anchors and menus |
| `theme` | `dark` | black background; default is white |
| `divider` | `true` | line above the section |
| `spacing` | `tight`, `flush` | `tight` = reduced padding, `flush` = no padding above |
| `header` | see below | heading of the section |

`header`: `eyebrow` (max 40 characters), `title` (max 60 characters, at most one `<br>`),
`description` (max 220 characters), `count` (max 20 characters), `link` (one link:
`btn_label`, `btn_link`, `target_blank`). `description_width: narrow` keeps the description on a
narrow column. Above a filterable list, `count_pattern` (e.g. `"%d components"`) shows the number of
items that match the filter in place of a fixed `count`; then leave `labels.count` out of the section.

## Shared building blocks

**Buttons** — `buttons` is a list of `btn_label` (max 30 characters), `btn_link`,
`target_blank`, optional `style` (`outline`, `accent`) and `on_click`. **Maximum 2 buttons**:
the first is solid, the second outlined. Entries after the second are ignored.

**Links** — same fields as a button; rendered as text with an arrow. Maximum 3 per card.

**Tags** — list of strings, max 25 characters each, maximum 3 per element.

**Text fields** accept Markdown (`**bold**`, links, lists). Titles are plain text; `<br>` is
allowed to control the line break.

**Images** — `img_back`, `img_back_alt` (always fill it in), `img_back_title`, `img_credit`,
`enlargeable: true` to open the image in a lightbox. Use landscape images, at least 1200px wide.

## Sections

### hero.html
Page opener. One per page, always first (after `subnav.html` if present).

| Field | Limit |
| --- | --- |
| `eyebrow` | 40 characters |
| `title` | 60 characters, max 3 lines |
| `subtitle` | 450 characters |
| `tags` | max 3 |
| `buttons` | max 2 |
| `video` | one: `btn_label`, `video` (embed URL) |
| `image` | background image, optional |
| `subtitle_width` | `narrow` keeps a short subtitle on a narrow column, optional |
| `aside` | `next-event` or `recurring-events`, optional |
| `aside_wide` | `true` gives the aside more than half of the row (used with `recurring-events`) |
| `visual` | image on the right, optional; not together with `aside` |
| `stack` | exactly 3 images shown as an overlapping pile on the right (hidden on small screens); not together with `aside` or `visual` |
| `stack_source` + `stack_titles` | the same pile made of 3 cards read from a data file: `stack_source: datasets` and the 3 `title`s to show (tag, status, title and chips of each) |
| `theme` | `light` for a white hero |
| `opener` | key of a web component in `params.web_components` that takes `background-image` (the catalog search, `search_box`); once its script address is known it opens the page with `image` as its background, and the hero follows it without the image. Without the address the hero is unchanged |

### card-grid.html
Grid of cards. `columns`: 1–4 (default 3). `style`: `joined` (default, shared borders),
`boxed` (separate boxes), `columns` (vertical dividers only), `plain` (no borders).
`links_style`: `ruled` (line above the links) or `buttons`. Cards come from `items`, or from a data file
with `source: <name>` (`src/data/<name>.yml`, list `items`, or the list named by `source_list`): use it when
the same cards appear on more than one page, as tools and APIs do. `size`: `large` (22px titles, taller
cards, for 3–4 columns of key messages) or `wide` (2 columns, roomy padding, body-size text);
without it cards are compact. `items`: **max 12 cards**, ideally a multiple of `columns`.
In a `plain` grid, cards with an `icon` are feature highlights (large title), cards with a `tag`
are steps.

Card fields, all optional: `image` + `image_alt` (16:9, shown at the top), `icon` (SVG path), `logo`, `tag` (+ `tag_style: solid`), `status`, `eyebrow`, `badge`,
`title` (max 60 characters), `subtitle`, `description` (max 220 characters, or a list of max
9 points), `facts` (max 2 short lines), `chips` (max 3), `meta`, `link_list` (max 6 links), `links` (max 3),
`inverse: true` to highlight one card.

### catalog.html
Cards read from a data file (`src/data/<source>.yml`, key `items`), as a grid or a carousel.
Used for datasets (`source: datasets`) and web components (`source: web_components`).
Each item is a card plus `filters` (list of keys) and `featured: true`.

| Field | Notes |
| --- | --- |
| `source` | name of the data file, required |
| `layout` | `grid` (default) or `carousel` |
| `columns` | default 4 |
| `featured` | `true` shows only featured items (use 4) |
| `limit` | maximum number of items |
| `page_size` | cards visible at once in a grid (use a multiple of `columns`, max 8) |
| `filter_values` | keys shown as filter buttons, max 6; needs `labels.all` and `labels.count` |
| `buttons` | max 1, centred below the cards |

To add a dataset or a web component, add an item to the data file: no page has to change.

### gallery.html
Square photos, four per row. `items`: `img`, `alt`; a multiple of 4, **max 12**.

### media-text.html
Image or video next to text. `media_position`: `left` (default) or `right`; alternate them
when several follow each other. Fields: image fields or `video` (with neither, the text takes the
whole row), `crop: true` to crop a photo to 4:3 (not for graphics or diagrams), `icon`, `eyebrow`, `title`
(max 70 characters), `tags` (max 3), `description` (max 700 characters), `buttons` (max 2),
`links` (max 3), `cards` (exactly 2 small cards), `details_title` + `details` (max 4 rows of
`label`, `value`) + `details_link`.

### text.html
Text in a readable column. `eyebrow`, `title` (max 80 characters), `description` (no limit,
Markdown), `buttons` (max 2), `wide: true` to use the full width.

### stats.html
Key figures. `items`: **exactly 4**, each with `value` (max 4 characters), `suffix` (1
character, e.g. `+`), `label` (max 30 characters). Use `count_of: providers | consumers |
certified | partnerships` instead of `value` to show the real number of organisations listed in
`src/data/community.yml`. Optional `lead` (`eyebrow`, `title` max 140 characters,
`description` max 220, `buttons` max 1, `video`) places the figures next to an introduction.

### use-cases.html
Teasers of the use case pages, highest `short.weight` first. `layout`: `grid` (default),
`carousel` or `list` (with tag filter and pagination; needs `labels.all`, `labels.count`,
`labels.range` and optional `page_size`, default 9). `limit` (use 3 for a grid), `tag`,
`exclude_current`, `link_label`.

### logos.html
Organisation logos. `source`: key of `src/data/community.yml`, or `items` (`name`, `img`,
`link`). `columns` (default 6), `limit`, `more_label` (pattern with `%d`) + `more_link`.

### quote.html
Testimonials. `source`: key of `src/data/quotes.yml`, or `items`, or one quote given directly
(`description` max 320 characters, `title` = name, `subtitle` = role). Several quotes become a
carousel. `style: outline` for a white box. Optional `buttons` (max 2) below the quote.

### banner.html
One message, one action. `eyebrow`, `title` (max 90 characters), `description` (max 220
characters), and **one** of `link` or `buttons` (1 button). `style: outline` for a white box, `style: ruled` for a plain row under a line that closes the
section above (use it with `spacing: flush`),
`note` for a secondary text link. Optional `countdown`: `deadline` (`YYYY-MM-DDTHH:MM:SS`) and the
labels `days`, `hours`, `minutes`; it disappears by itself once the deadline has passed.

### cta.html
Closing call to action, normally last and with `theme: dark`. `title` (max 60 characters,
max 2 lines), `title_width: narrow` to wrap a short title earlier, `buttons` (**1**).

### table.html
`headers` (list of texts, or `title` + `note`), `rows` (list of lists; HTML allowed in cells).
Max 5 columns. `style`: `comparison` (centred values) or `plain` (lines only).

### timeline.html
`jump_label`, `milestone_label`, `milestones_label`, `periods` (**max 6**): `year`, `label`,
`description` (max 160 characters), `items` (cards: `title`, `badge`, `subtitle`,
`description`, `inverse`; max 6 per period).

### subnav.html
Sticky in-page menu, first entry of the page. `items` (**max 6**: `btn_label`, `btn_link`
pointing to an `identifier`), optional `action` (one button).

### split.html
Two sections side by side. `columns`: **exactly 2**, each a section (`partial`, `header`,
`identifier` and its fields).

### community-hub.html
The next event next to community channels. `image`, `image_alt`, `items`: **exactly 4** cards.

### link-list.html
Rows of titled links. `items`: `title`, optional `note`, `btn_label`, `btn_link`,
`target_blank`. No limit.

### Other sections
`image.html` and `video.html` (full width), `web-component.html` (`component`: key of
`params.web_components`; see "Add Web Components" in the README for the fields of an entry), `video-list.html` (the video library from `src/data/videos.yml`),
`content.html` (the Markdown body of the page), `pager.html` (`previous`, `next`, each with
`label`, `title`, `link`; or `source: events` to link the events before and after the current one).

## Placeholders

`/img/placeholder.png` marks an image that still has to be provided, and `btn_link: "#"` a
link whose destination is not known yet. Search for both before going live.

## Events

Events live in `src/data/events.yml`; texts of the event components are under `labels` in the
same file. An event may set `recurrence` (e.g. `Annual · May`, max 20 characters), shown as
a tag on its card.

- `events-list.html` — all events with type filter, past toggle and pagination. Fields:
  `page_size`, `heading_upcoming`, `heading_all`, `labels`.
- `event-hero.html` — opener of an event page: `title`, optional `subtitle`, `details`
  (max 2 extra rows of `label`, `value`), `buttons` (the first may set `style: accent` to take the event colour)
  (max 2). Date, time, place, type and image are read from the entry of `events.yml` whose
  first button links to the page.
- `program.html` — `rooms` is a list of `name`, `description`, `sessions`. A session has
  `time` (`HH:MM`), `title`, `track`, `speakers` (max 3: `name`, `url`, `org`, `org_url`),
  `slides`, `video`, `repository`, and `break: true` for pauses. The length shown next to the room is
  worked out from the start of the next session in the same room or of the next break. The green bar with
  the date folds the list. `header.title_from: event_date` uses the date of the event as section title. Rooms are data: add or remove
  entries of `rooms` to change them, never the template. With more than one room the search and
  the track/room filters appear automatically.
- `editions.html` — links between the pages sharing `event_series` (ordered by `edition`).
- **Next event** (`aside: next-event`, `community-hub.html`) — shows the first event that has
  not ended yet, labelled "Upcoming" or "Happening now". It is hidden when no event is active.
  The choice is made in the browser, so it is correct even between two deployments.

## Small screens

Below 768px the same sections follow the mobile mockups; nothing has to be set per page.
The rules live in the "Small screens" block at the end of `odh.css`.

- Gutters are 20px, body text is smaller, buttons take the full width.
- Section headers stack: label, title, link. Line breaks (`<br>`) in titles are ignored, so
  always write a space before `<br>` ("with <br>real"), otherwise the two words join.
- Joined card grids, use case teasers and the community hub become lists separated by lines;
  a card with an icon shows it on the left of its label and title.
- `aside: next-event` in a hero is shown as a coloured strip under the hero.
- `logos.html`: `mobile_limit` sets how many logos are shown and `mobile_more_label`
  (printf pattern, escape a leading plus: `"\\+ %d more partners"`) links to `more_link`.
- The menu (below 1200px) is a side panel: partner link, next event, then the menu entries;
  entries with children unfold in place.
- Footer: the link columns fold, the social links show the icons set in
  `params.footer.social_media`, and `params.footer.legal` lists the links next to the copyright.
