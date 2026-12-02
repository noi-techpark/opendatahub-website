---
seo:
  title: "Community | Collaborate and grow with Open Data Hub"
  description: "Join the Open Data Hub community to share knowledge, drive innovation, and collaborate on impactful data solutions for businesses and developers."
  keywords:
footer_divider: true

sections:
  - partial: hero.html
    eyebrow: Community
    title: "The people and organisations <br>behind Open Data Hub."
    subtitle_width: narrow
    subtitle: "Data providers, data consumers, researchers and developers — building the future of territorial data together."
    buttons:
      - btn_label: Join the community
        btn_link: /register
      - btn_label: Get involved
        btn_link: /community/get-involved

  - partial: stats.html
    items:
      - count_of: providers
        suffix: "+"
        label: Data providers
      - count_of: consumers
        suffix: "+"
        label: Data consumers
      - count_of: certified
        label: Certified technology providers
      - count_of: partnerships
        label: Partnerships & alliances

  - partial: media-text.html
    theme: dark
    header:
      eyebrow: Contributor of the year
      title: "Celebrating exceptional contributions to open data."
    eyebrow: 2026 winner
    title: "Eduardo Martins Guerra"
    description: "Recognised for bringing Open Data Hub into the academic world and connecting students with the community as contributors."
    links:
      - btn_label: See details
        btn_link: /community/contributor-of-2026
    details_title: Past winners
    details:
      - label: "2025"
        value: "[Matthias Dieter Wallnöfer](/community/contributor-of-2025)"
      - label: "2024"
        value: "[Henri Egger](/community/contributor-of-2024)"
    details_link:
      btn_label: View all winners
      btn_link: /community/contributor-of-the-year
    img_back: "/img/contributor-of-the-year-2026.jpg"
    crop: true
    img_back_alt: "Open Data Hub Contributor of the Year 2026"

  - partial: card-grid.html
    header:
      eyebrow: Who we are
      title: "The organisations that make it work."
      link:
        btn_label: Get involved
        btn_link: /community/get-involved
    columns: 4
    size: large
    links_style: ruled
    items:
      - title: Data Consumers
        description: "Companies and teams that integrate Open Data Hub data into their own solutions."
        links:
          - btn_label: Learn more
            btn_link: "#data-consumers"
      - title: Data Providers
        description: "Institutions and companies that share their data with the platform under an open licence."
        links:
          - btn_label: Learn more
            btn_link: "#data-providers"
      - title: Certified Technology Providers
        description: "Software officially certified to integrate with Open Data Hub."
        links:
          - btn_label: Learn more
            btn_link: "#certified-technology-providers"
      - title: Partnerships & Alliances
        description: "Alliances and international standards we help shape and adopt."
        links:
          - btn_label: Learn more
            btn_link: "#partnerships"

  - partial: card-grid.html
    theme: dark
    header:
      eyebrow: Get involved
      title: "Find your role in the community."
      link:
        btn_label: Read full guide
        btn_link: /community/get-involved
    columns: 3
    size: large
    items:
      - title: Data Consumer
        description: "Explore datasets, use web components, give feedback."
        link_list:
          - btn_label: Datasets
            btn_link: /datasets
          - btn_label: Web Components
            btn_link: /web-components
          - btn_label: Data Browser
            btn_link: https://databrowser.opendatahub.com/
            target_blank: true
          - btn_label: Data Access
            btn_link: /services/data-access
          - btn_label: Resources
            btn_link: /resources
        links:
          - btn_label: Start here
            btn_link: /services/data-access
      - title: Data Provider
        description: "Share your data under an open licence and join the network."
        link_list:
          - btn_label: Data Sharing
            btn_link: /services/data-sharing
          - btn_label: Certification
            btn_link: /services/certification
        links:
          - btn_label: Start here
            btn_link: /services/data-sharing
      - title: Core Contributor
        description: "Help shape the platform. Contribute code or ideas."
        link_list:
          - btn_label: GitHub
            btn_link: https://github.com/noi-techpark
            target_blank: true
          - btn_label: Project ideas
            btn_link: /project-ideas/
        links:
          - btn_label: Start here
            btn_link: /community/get-involved

  - partial: community-hub.html
    header:
      eyebrow: Stay connected
      title: "The community lives here too."
      link:
        btn_label: All events
        btn_link: /events
    image: "/img/home/latest_open_data_hub_day.jpg"
    image_alt: "Speaker presenting to the audience at Open Data Hub Day"
    items:
      - eyebrow: Newsletter
        title: "Monthly digest of new datasets & community work."
        links:
          - btn_label: Subscribe
            btn_link: /community/get-involved
      - eyebrow: GitHub
        title: "Contribute to Open Data Hub core."
        links:
          - btn_label: Open on GitHub
            btn_link: https://github.com/noi-techpark
            target_blank: true
      - eyebrow: Telegram
        title: "Live channel for Q&A with the Open Data Hub team."
        links:
          - btn_label: Join channel
            btn_link: https://t.me/OpenDataHub
            target_blank: true
      - eyebrow: Video library
        title: "Watch past Open Data Hub Day sessions & workshops."
        links:
          - btn_label: Watch videos
            btn_link: /events/video-library

  - partial: logos.html
    identifier: data-providers
    theme: dark
    header:
      eyebrow: Data providers
      title: "The organisations that share their data."
    source: providers

  - partial: logos.html
    identifier: data-consumers
    header:
      eyebrow: Data consumers
      title: "The teams building with our data."
    source: consumers

  - partial: split.html
    theme: dark
    columns:
      - partial: logos.html
        identifier: certified-technology-providers
        header:
          eyebrow: Certified technology providers
          description: "Companies whose software is officially certified to integrate with Open Data Hub."
        source: certified
        columns: 3
      - partial: logos.html
        identifier: partnerships
        header:
          eyebrow: Partnerships & alliances
          description: "Alliances and international standards we help shape and adopt."
        source: partnerships
        columns: 3

  - partial: media-text.html
    media_position: right
    eyebrow: Open source
    title: "Open code, open data, open community."
    description: "Open Data Hub is built in the open. The code, the roadmap and the discussions are public, and anyone can read them, propose an idea or send a first patch."
    links:
      - btn_label: Code of conduct
        btn_link: https://github.com/noi-techpark/opendatahub-website/blob/main/CODE_OF_CONDUCT.md
        target_blank: true
      - btn_label: Project ideas
        btn_link: /project-ideas/
      - btn_label: GitHub
        btn_link: https://github.com/noi-techpark
        target_blank: true
    img_back: "/img/placeholder.png"
    crop: true
    img_back_alt: ""

  - partial: cta.html
    theme: dark
    title: "Ready to join the community?"
    buttons:
      - btn_label: Join the community
        btn_link: /register
---
