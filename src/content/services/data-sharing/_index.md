---
aliases: /data-sharing
seo:
  title: "Data Sharing | Open Data Hub for secure data sharing"
  description: "Share your data with Open Data Hub. We manage and securely distribute your datasets, ensuring seamless access for collaboration and innovative applications."
  keywords:
footer_divider: true

sections:
  - partial: hero.html
    eyebrow: Services · Data Sharing
    title: "Data Sharing: share your <br>data online."
    subtitle: "Data that stays inside one organisation creates no value beyond it. Share your datasets securely and in real time through our standardised data sharing API, and connect with a broader digital innovation ecosystem."
    tags: [Data provider]

  - partial: card-grid.html
    header:
      eyebrow: What you get
      title: "By sharing your data, you will get"
    columns: 2
    style: columns
    items:
      - description: |-
          - Visibility of your data
          - Visibility as a data provider in the Open Data Hub community
          - Advanced infrastructure for standardised data sharing
          - Documentation
          - Web Component store for demo apps
          - Regular communication towards data consumers
          - Statistical overview on data consumption
          - Ticket queue for handling requests and problems
          - Error monitoring and escalation
      - eyebrow: Invest now on your valuable data
        description: "One-off cost for the development of a data collector that automatically queries the source API and returns the data according to the data structure of the Open Data Hub."
        links:
          - btn_label: Get started
            btn_link: "/contact?contact-reason=data-sharing"
            style: underline

  - partial: use-cases.html
    divider: true
    layout: carousel
    link_label: Read case study

  - partial: banner.html
    spacing: flush
    eyebrow: How to start
    title: "Requires a short intro call with our team."
    link:
      btn_label: Contact us
      btn_link: "/contact?contact-reason=data-sharing"

  - partial: card-grid.html
    spacing: flush
    header:
      eyebrow: Timeline
      title: "Up and running in just two months"
      description: "The development time for a data collector depends on the complexity of the shared data. Typically, the development time is around 2 months, which we usually break down into 4 sprints:"
      link:
        btn_label: Quickstart guide
        btn_link: /resources
    columns: 4
    items:
      - eyebrow: Sprint 1 · Weeks 1–2
        description: "Basic configuration of the data collector."
      - eyebrow: Sprint 2 · Weeks 3–4
        description: "Development of the adapter part with respect to the customer's API."
      - eyebrow: Sprint 3 · Weeks 5–6
        description: "Development of the adapter part of the Open Data Hub API."
      - eyebrow: Sprint 4 · Weeks 7–8
        description: "Testing and production start of the application."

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

  - partial: quote.html
    spacing: flush
    source: general

  - partial: cta.html
    theme: dark
    title: "Ready to get started?"
    buttons:
      - btn_label: Contact us
        btn_link: "/contact?contact-reason=data-sharing"
---
