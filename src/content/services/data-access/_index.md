---
aliases: /data-access
seo:
  title: "Data Access | Open Data Hub to explore and integrate Data"
  description: "Discover Data Access with Open Data Hub. Explore available datasets, integrate data into your digital solutions and unlock smarter data-driven insights."
  keywords:
footer_divider: true

sections:
  - partial: hero.html
    eyebrow: Services · Data Access
    title: "Data Access: understand now <br>how to build on open data."
    subtitle: "Building on public data usually means chasing scattered sources and formats that change without notice. The Open Data Hub Data Access platform provides reliable, documented and real-time datasets through a stable, machine-readable channel."
    tags: [Data consumer]

  - partial: card-grid.html
    header:
      eyebrow: What you get
      title: "Two ways to use the Data Access service."
    columns: 2
    style: columns
    items:
      - eyebrow: Data viewer
        title: "Accessing data as a registered data consumer, you will get"
        description: |-
          - single machine-readable data
          - documented and stable channel
          - updated and real-time data
          - visibility as a data consumer in the Open Data Hub community
          - mailing with regular communications
          - early communication in case of breaking changes of the datasets
          - direct contact to data providers upon request
        links:
          - btn_label: Join the community
            btn_link: /community
            style: underline
      - eyebrow: App developer
        title: "Building on the API, you will get"
        description: |-
          - a free, well-documented API platform
          - seamless integration of real-time and historical data
          - hundreds of datasets across mobility, tourism, environment and culture
          - ready-to-use web components from the Web Components Store
          - the quota limit that fits the needs of your application
          - data released under an Open Data licence
        links:
          - btn_label: Quota limits documentation
            btn_link: https://github.com/noi-techpark/odh-docs/wiki/Api-Quota
            target_blank: true
            style: underline

  - partial: use-cases.html
    divider: true
    layout: carousel
    link_label: Read case study

  - partial: banner.html
    spacing: flush
    eyebrow: How to start
    title: "Available self-service — no approval needed."
    link:
      btn_label: Access data
      btn_link: /datasets

  - partial: card-grid.html
    spacing: flush
    header:
      eyebrow: Tools
      title: "Build with Open Data Hub."
      link:
        btn_label: Quickstart guide
        btn_link: /resources
    columns: 4
    items:
      - eyebrow: Explore
        title: Data Browser
        description: "Search, filter and explore regularly updated Open Data in machine-readable formats."
        links:
          - btn_label: Open
            btn_link: https://databrowser.opendatahub.com/
            target_blank: true
      - eyebrow: Analyse
        title: Analytics Tool
        description: "Near-real time and historical data from sensors and stations, in context."
        links:
          - btn_label: Open
            btn_link: https://analytics.opendatahub.com/
            target_blank: true
      - eyebrow: Integrate
        title: Web Components Store
        description: "Ready-to-use components built on Open Data Hub data, for your site or app."
        links:
          - btn_label: Browse
            btn_link: https://webcomponents.opendatahub.com/
            target_blank: true
      - eyebrow: Datasets
        title: Datasets list
        description: "Hundreds of datasets to power your next digital service, with documentation."
        links:
          - btn_label: Browse
            btn_link: /datasets

  - partial: table.html
    identifier: pricing
    spacing: flush
    header:
      eyebrow: Pricing
      title: "Three access levels."
    style: comparison
    headers:
      - ""
      - title: Unregistered
        note: (free)
      - title: Basic
        note: (free)
      - title: Premium
        note: (for a fee)
    rows:
      - - "<a href='https://github.com/noi-techpark/odh-docs/wiki/Historical-Data-and-Request-Rate-Limits'>Maximum Request Period for <b>Historical Data</b></a>"
        - "5 – 100 days"
        - "1.000 days"
        - "unlimited"
      - - "<a href='https://github.com/noi-techpark/odh-docs/wiki/Historical-Data-and-Request-Rate-Limits'>Maximum <b>Requests Per Second</b></a>"
        - "10 – 20 RPS"
        - "50 RPS"
        - "200 RPS"
      - ["Access to all <b>Open Data</b> provided", "&#10003;", "&#10003;", "&#10003;"]
      - ["<b>Notification</b> about API and Datasets changes", "", "&#10003;", "&#10003;"]
      - ["<b>Intermediation</b> with Data Providers", "", "&#10003;", "&#10003;"]
      - ["<b>Basic support</b> in API implementation", "", "&#10003;", "&#10003;"]
      - ["<b>Premium service</b> specific to SLA requirements", "", "", "&#10003;"]

  - partial: quote.html
    spacing: flush
    source: general

  - partial: cta.html
    theme: dark
    title: "Ready to get started?"
    buttons:
      - btn_label: Register
        btn_link: /register
---
