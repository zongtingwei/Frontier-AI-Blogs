# Explore Google Cloud hosted Looker instances using Connected Sheets

Source: https://workspaceupdates.googleblog.com/2023/02/connected-sheets-looker.html

### What’s changing

We’re adding the ability to interactively explore modeled data from [Looker](https://support.google.com/looker-studio/answer/6283323?hl=en&ref_topic=6267740), Google Cloud’s modern business intelligence platform, using [Connected Sheets](https://support.google.com/a/answer/9604541?hl=en). This brings connectivity between the familiar interface of Google Sheets and the [50+ data sources](https://cloud.google.com/looker/docs/connected-sheets) available within Looker’s open ecosystem, including BigQuery, Cloud SQL, Snowflake, and Redshift.

From a single source of truth, you can analyze data using pivot tables, charts, formulas, and other integrated data sources. Additionally, with this live connection, access is secured and your data will stay up to date.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg3XMB8KOmqM3EiI538xr29Tg5bJl4mGJuCfzMGwIxtnlAd0ZC4vFlZwgpWMHLXFHSpqQNPjcLBCkpGQ0ebmUFKozzkqgKK-y82HzDd2xQmf9UlWlxvCqAzt4_WPuWXH5daVMJvGlmbbCWktcrx-YYBSIDFwT5wC-XB5rUdIxbD4KBf4jqD_m7fNuKG/s16000/Looker_blog_demo_4.gif)

### Getting started

- **Admins:** 
- In order for users to take advantage of this feature, make sure Connected Sheets for Looker is enabled in [Looker's Admin menu](https://cloud.google.com/looker/docs/connected-sheets).
- Visit the Help Center to learn more about using [Connected Sheets](https://support.google.com/a/answer/9604541).
- **End users:** 
- If enabled by your admin, follow these steps to explore Looker data using Connected Sheets:
- In a Google Sheet navigate to *“Data” > “Data connectors” > “Connect to Looker” > enter in the URL of a Looker instance,* for example: [https://example.looker.com](https://example.looker.com).  You will then need to authorize Sheets to access your Looker data. After you connect to an Explore, you can see the available data and continue your analysis in Google Sheets.
- Visit the Help Center to learn more about [Connected Sheets for Looker](https://support.google.com/docs/answer/12822123).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on February 1, 2023

### Availability

- Available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Fundamentals, Education Plus, Education Standard, the Teaching and Learning Upgrade, Frontline, and Nonprofits
- Not available legacy G Suite Basic and Business customers
- Available to users with personal Google Accounts
