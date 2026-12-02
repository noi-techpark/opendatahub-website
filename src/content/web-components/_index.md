---
seo:
  title: "Web Components | Pre-built data integration widget"
  description: "Explore our collection of pre-built web components enriched with Open Data Hub datasets. Easily integrate tourism, weather and mobility data into your website or app."
  keywords:
footer_divider: true

sections:
  - partial: hero.html
    eyebrow: Web Components
    title: "Pre-built widgets, enriched <br>with Open Data Hub data."
    subtitle_width: narrow
    stack:
      - /img/placeholder.png
      - /img/placeholder.png
      - /img/placeholder.png
    subtitle: "Maps, charts, lists and calendars powered by real territorial data. Configure with a few attributes, drop the tag into any website or app — no backend, no API key."
    buttons:
      - btn_label: Check out the store
        btn_link: https://webcomponents.opendatahub.com
        target_blank: true
        style: outline

  - partial: catalog.html
    header:
      eyebrow: Most appreciated
      title: "The components teams reach for first."
      link:
        btn_label: All components
        btn_link: https://webcomponents.opendatahub.com
        target_blank: true
    source: web_components
    featured: true
    layout: carousel

  - partial: media-text.html
    divider: true
    eyebrow: What is a web component?
    title: "A self-contained widget you embed with one tag."
    description: "Each web component is a ready-made, framework-agnostic widget powered live by Open Data Hub. Set a few attributes, paste the tag, and it renders anywhere — no build step, no server."
    buttons:
      - btn_label: How to use it
        btn_link: "#how-to"
      - btn_label: Explore
        btn_link: "#catalogue"
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: card-grid.html
    theme: dark
    header:
      eyebrow: Advantages
      title: "Why build with web components."
    columns: 4
    style: plain
    items:
      - icon: /icon/features/database.svg
        title: Data availability
        description: "40+ components ready to use, fed by real-time and historical data refreshed continuously."
      - icon: /icon/features/code.svg
        title: Easy integration
        description: "Copy the HTML tag and you're done — no backend to maintain and nothing to deploy."
      - icon: /icon/features/share.svg
        title: Open source
        description: "Every component is released under the AGPL-3.0 licence — free to use, inspect and fork."
      - icon: /icon/features/grid.svg
        title: Framework agnostic
        description: "Works with any stack — React, Vue, Angular or plain HTML. The standard does the rest."

  - partial: catalog.html
    identifier: catalogue
    header:
      eyebrow: Explore by category
      title: "Browse the catalogue by topic."
      description: "A growing collection of components across mobility, tourism, weather and environment — each one openly accessible and ready to embed."
      description_width: narrow
      count_pattern: "%d components"
      link:
        btn_label: View all in store
        btn_link: https://webcomponents.opendatahub.com
        target_blank: true
    source: web_components
    layout: carousel
    filter_values: [weather, mobility, tourism, events, environment]
    labels:
      all: All

  - partial: catalog.html
    spacing: flush
    header:
      eyebrow: Explore by typology
      title: "Browse the catalogue by widget type."
      description: "Whether you need a map, a chart, a list or a calendar, pick the format that fits your page and configure it from there."
      link:
        btn_label: View all in store
        btn_link: https://webcomponents.opendatahub.com
        target_blank: true
    source: web_components
    layout: carousel
    filter_values: [maps, charts, lists, calendars, galleries]
    labels:
      all: All
      count: "%d components"

  - partial: media-text.html
    identifier: how-to
    divider: true
    eyebrow: How to add a web component
    title: "From the store to your page in minutes."
    description: "Pick a component, copy the generated tag and paste it into your CMS or template. We'll walk you through it for the most common platforms."
    buttons:
      - btn_label: View WordPress tutorial
        btn_link: "#"
      - btn_label: View TYPO3 tutorial
        btn_link: "#"
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: media-text.html
    divider: true
    eyebrow: Build your own
    title: "Build your own on top of our data."
    description: "Developers can create and publish new components against the Open Data Hub APIs. Follow the guidelines, reuse the shared toolkit and submit to the store."
    buttons:
      - btn_label: View all tutorials
        btn_link: "#"
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: use-cases.html
    divider: true
    header:
      eyebrow: Use cases
      title: "Components in the real world."
      link:
        btn_label: All use cases
        btn_link: /use-cases
    limit: 3
    link_label: Read case study

  - partial: cta.html
    theme: dark
    title: "Need a web component for your data?"
    buttons:
      - btn_label: Contact us
        btn_link: /contact
---
