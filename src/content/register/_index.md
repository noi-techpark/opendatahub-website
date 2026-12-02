---
seo:
  title: "Registration | Become an Open Data Hub registered user"
  description: "Register to log in to all Open Data Hub tools, such as the Data Browser and the Analytics Tool."
  keywords:

sections:
  - partial: hero.html
    eyebrow: Get started
    title: "Register to unlock the full Open <br>Data Hub."
    subtitle_width: narrow
    subtitle: "By registering, you will be able to log in to all Open Data Hub tools, such as the Data Browser and the Analytics Tool."

  - partial: card-grid.html
    header:
      eyebrow: Get involved
      title: "Which role fits you?"
      link:
        btn_label: Read full guide
        btn_link: /community/get-involved
    columns: 3
    size: large
    links_style: buttons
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
          - btn_label: Register as data consumer
            btn_link: "https://auth.opendatahub.com/auth/realms/noi/protocol/openid-connect/registrations?client_id=com.opendatahub&response_type=code&scope=openid+email&redirect_uri=https://opendatahub.com&kc_locale="
      - title: Data Provider
        description: "Share your data under an open licence and join the network."
        link_list:
          - btn_label: Data Sharing
            btn_link: /services/data-sharing
          - btn_label: Certification
            btn_link: /services/certification
        links:
          - btn_label: Register as data provider
            btn_link: "https://auth.opendatahub.com/auth/realms/noi/protocol/openid-connect/registrations?client_id=com.opendatahub&response_type=code&scope=openid+email&redirect_uri=https://opendatahub.com&kc_locale="
      - title: Core Contributor
        description: "Help shape the platform. Contribute code or ideas."
        link_list:
          - btn_label: GitHub
            btn_link: https://github.com/noi-techpark
            target_blank: true
          - btn_label: Project ideas
            btn_link: /project-ideas/
        links:
          - btn_label: Register as core contributor
            btn_link: "https://auth.opendatahub.com/auth/realms/noi/protocol/openid-connect/registrations?client_id=com.opendatahub&response_type=code&scope=openid+email&redirect_uri=https://opendatahub.com&kc_locale="

  - partial: card-grid.html
    theme: dark
    header:
      eyebrow: What you get
      title: "Why should I register?"
      link:
        btn_label: Read full guide
        btn_link: /community/get-involved
    columns: 3
    style: columns
    items:
      - eyebrow: Tools
        description: "You will be able to log in to all Open Data Hub tools, such as the **[Data Browser](https://databrowser.opendatahub.com/)** and the **[Analytics Tool](https://analytics.opendatahub.com/)**."
      - eyebrow: Default access rights
        description: "Once you have registered as a private user, you will automatically receive **[Basic Data Access rights](/services/data-access/#pricing)**. Companies and organisations wishing to become official Data Consumers need to sign the free Basic Data Access contract."
      - eyebrow: Additional permissions
        description: "If you need additional permissions for specific resources or datasets, please contact us at **[help@opendatahub.com](mailto:help@opendatahub.com)**."

  - partial: banner.html
    theme: dark
    spacing: flush
    style: ruled
    description: "If you're looking for even more options, you can also choose to access our **Data Access** service, which offers higher request limits and additional services."
    buttons:
      - btn_label: "Need more? See Data Access pricing"
        btn_link: /services/data-access/#pricing
        style: outline

  - partial: banner.html
    header:
      eyebrow: Registration
      title: "Start your journey with the Open Data Hub today."
    style: outline
    eyebrow: Registration form
    description: "Registration and login are handled by the Open Data Hub authentication service. You will be redirected to complete the form and confirm your email address."
    buttons:
      - btn_label: Register now
        btn_link: "https://auth.opendatahub.com/auth/realms/noi/protocol/openid-connect/registrations?client_id=com.opendatahub&response_type=code&scope=openid+email&redirect_uri=https://opendatahub.com&kc_locale="
    note:
      btn_label: "Existing account? Log in"
      btn_link: "https://auth.opendatahub.com/auth/realms/noi/protocol/openid-connect/auth?client_id=com.opendatahub&response_type=code&scope=openid+email&redirect_uri=https://opendatahub.com&kc_locale="
---
