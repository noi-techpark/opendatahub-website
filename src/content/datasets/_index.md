---
seo:
  title: "Datasets | Explore diverse data for smarter solutions"
  description: "Discover a variety of datasets in domains like mobility, tourism, environment, and more. Access and integrate data to create innovative digital solutions."
  keywords:
footer_divider: true

sections:
  - partial: hero.html
    eyebrow: Datasets
    title: "Real data. <br>Ready to use."
    subtitle_width: narrow
    stack_source: datasets
    stack_titles: ["Parking real-time availability", "South Tyrol POIs", "Air quality stations"]
    subtitle: "240+ datasets on mobility, tourism, environment and agriculture — open, standardised, always up to date."
    buttons:
      - btn_label: Explore datasets
        btn_link: "#catalogue"
      - btn_label: Access the API
        btn_link: /resources/#apis

  - partial: catalog.html
    header:
      eyebrow: Most used datasets
      title: "Start with the most popular ones."
      link:
        btn_label: All datasets
        btn_link: https://databrowser.opendatahub.com/
        target_blank: true
    source: datasets
    featured: true
    layout: carousel

  - partial: media-text.html
    divider: true
    eyebrow: What is a dataset?
    title: "Structured data, ready to integrate."
    description: "A dataset is a collection of records on a single topic — parking, weather stations, accommodation, trails — collected from a certified provider and published in a standardised, machine-readable model. Every dataset exposes the same metadata, the same API patterns and the same licence information, so what you learn on one applies to all the others."
    buttons:
      - btn_label: Open Data Browser
        btn_link: https://databrowser.opendatahub.com/
        target_blank: true
      - btn_label: Read the docs
        btn_link: https://docs.opendatahub.com
        target_blank: true
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: card-grid.html
    theme: dark
    header:
      eyebrow: Why Open Data Hub
      title: "Data you can build a product on."
    columns: 4
    style: plain
    items:
      - icon: /icon/features/clock.svg
        title: Always up to date
        description: "Real-time and historical data updated continuously by the providers themselves."
      - icon: /icon/features/layers.svg
        title: Standardised formats
        description: "REST, MQTT, GraphQL, SPARQL, JSON and CSV — one data model across all domains."
      - icon: /icon/features/unlock.svg
        title: Open & free
        description: "Most datasets are openly accessible without an API key; selected ones on request."
      - icon: /icon/features/database.svg
        title: 240+ datasets
        description: "Mobility, tourism, environment, agriculture, energy and municipal services."

  - partial: catalog.html
    identifier: catalogue
    header:
      eyebrow: Explore by domain
      title: "Find data for your sector."
      link:
        btn_label: All datasets
        btn_link: https://databrowser.opendatahub.com/
        target_blank: true
    source: datasets
    page_size: 8
    filter_values: [mobility, tourism, environment, agriculture]
    labels:
      all: All
      count: "%d datasets"
    buttons:
      - btn_label: View all datasets
        btn_link: https://databrowser.opendatahub.com/
        target_blank: true

  - partial: banner.html
    spacing: flush
    eyebrow: Data providers
    title: "Want to share your data? Open Data Hub makes it easy to become a data provider."
    link:
      btn_label: Learn about Data Sharing
      btn_link: /services/data-sharing

  - partial: catalog.html
    spacing: flush
    header:
      eyebrow: Explore by data type
      title: "Real-time or historical?"
      link:
        btn_label: All datasets
        btn_link: https://databrowser.opendatahub.com/
        target_blank: true
    source: datasets
    page_size: 4
    filter_values: [real-time, historical, open, upon-request]
    labels:
      all: All
      count: "%d datasets"

  - partial: media-text.html
    spacing: flush
    eyebrow: How to access data
    title: "From discovery to integration <br>in minutes."
    description: "Browse the catalogue in the Data Browser, inspect the fields of a dataset and copy the ready-made API call. Open data needs no key: point your client at the endpoint and start reading. The docs cover filters, pagination, time ranges and the MQTT stream."
    buttons:
      - btn_label: Open Data Browser
        btn_link: https://databrowser.opendatahub.com/
        target_blank: true
      - btn_label: Read the docs
        btn_link: https://docs.opendatahub.com
        target_blank: true
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: media-text.html
    spacing: flush
    eyebrow: Share your data
    title: "Become a data provider."
    description: "Institutions, companies and researchers publish their data through Open Data Hub to make it findable and reusable. We help you pick the right licence, map your data to the shared model and keep it flowing — you keep ownership, we take care of distribution."
    buttons:
      - btn_label: Learn about Data Sharing
        btn_link: /services/data-sharing
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: use-cases.html
    divider: true
    header:
      eyebrow: Case studies
      title: "Datasets in the real world."
      link:
        btn_label: All use cases
        btn_link: /use-cases
    limit: 3
    link_label: Read case study

  - partial: cta.html
    theme: dark
    title: "Can't find the data you need?"
    buttons:
      - btn_label: Contact us
        btn_link: /contact
---
