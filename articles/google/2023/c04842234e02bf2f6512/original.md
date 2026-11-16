# Improving consistency of Gmail data across the Security Investigation Tool and BigQuery 

Source: https://workspaceupdates.googleblog.com/2023/05/update-gmail-data-security-investigation-tool-bigquery.html

### What’s changing

In August 2022, we announced the movement of the existing [Gmail logs in BigQuery](https://support.google.com/a/topic/7233311) to [Google Workspace logs and reports in BigQuery](https://support.google.com/a/topic/9079469), creating a single space to access all of your Google Workspace audit events.

To further improve this experience, you’ll see all Gmail log events from the Security Investigation Tool (SIT) in your Google Workspace logs and reports in BigQuery. This includes device types and post-delivery actions (for example open, delete, clicked links, and attachment downloads). This change will  give admins a more complete picture of Gmail activity happening in their domain, and bring consistency across reporting tools.

Use the table below to familiarize yourself with the newly added columns — [complete details can be found in our Help Center](https://support.google.com/a/answer/12384955).

### Getting started

- **Admins:** 
- Visit the Help Center to learn more about [Google Workspace logs and reports in BigQuery](https://support.google.com/a/topic/9079469?hl=en&ref_topic=4490889), [schemas for Gmail logs in BigQuery](https://support.google.com/a/answer/12384955) and [Gmail log events](https://support.google.com/a/answer/11479100).
- This update adheres to the standard BigQuery pricing — see here for [more information](https://cloud.google.com/bigquery/pricing#data_ingestion_pricing).
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now

### Availability

- Available to Google Workspace Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Plus, Education Standard
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers
