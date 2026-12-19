---
seo:
  title: "Events | Open Data Hub meetings and conferences"
  description: "Stay updated on Open Data Hub's upcoming events, including workshops, conferences and hackathons. Join our community to learn, collaborate and innovate in open data."
  keywords:
footer_divider: true

sections:
  - partial: hero.html
    eyebrow: Events
    title: "Join our official events"
    subtitle: "The next events where you can get in touch with Open Data Hub. Click on an event to get more information and register."
    aside: recurring-events
    aside_wide: true

  - partial: events-list.html
    page_size: 9
    heading_upcoming:
      eyebrow: Upcoming
      title: Next events
    heading_all:
      eyebrow: Upcoming & past
      title: All events
    labels:
      count: "%d events"
      range: "{from}–{to} of {total} events"
      toggle_past:
        show: Show past events
        hide: Hide past events

  - partial: cta.html
    theme: dark
    title: "Can't find what you're looking for?"
    buttons:
      - btn_label: Contact us
        btn_link: /contact
---
