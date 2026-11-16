# Workspace audit log exports in BigQuery now enriched with Drive label metadata  

Source: https://workspaceupdates.googleblog.com/2024/03/workspace-audit-log-exports-in-bigquery-drive-label-metadata.html

### What’s changing

[Google Workspace audit logs](https://support.google.com/a/answer/9725452?hl=en)enable admins to have visibility into activity on their data, such as file shares and downloads, when it occurred, and who within the organization performed the action. The

[Google Drive audit events](https://support.google.com/a/answer/11480192?hl=en)include activity on content your users create in Google Docs, Sheets, Slides, as well as the files that your users upload to Drive, such as PDFs and Microsoft Word files.

Today, we’re excited to announce that for admins who analyze these logs in [BigQuery](https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html), these events are now enriched with Drive labels metadata. Admins leverage [Drive labels](https://support.google.com/a/answer/9292382?hl=en) to apply descriptive metadata, such as file sensitivity, to Drive items. With the enrichment of label metadata on log events, admins can now focus their analysis on activity occurring on their most important files by filtering on label conditions. 


### Getting started

- **Admins:** Visit the Help Center to learn how to [set up service log exports to BigQuery.](https://support.google.com/a/answer/9079365) 
- **End users:** There is no end user setting for this feature.


### Rollout pace

- This feature is available now. 


### Availability

- Available to Enterprise Essentials Plus, Enterprise Standard and Enterprise Plus, Education Standard and Education Plus 


### Resources

- [Google Workspace Admin Help: Get started as a Drive labels admin](https://support.google.com/a/answer/9292382?hl=en) 
- [Google Workspace Updates Blog: Programmatically manage and apply Drive Labels using new API functionality](https://workspaceupdates.googleblog.com/2022/07/drive-labels-api.html) 
- [Google Workspace Updates Blog: Set default label values for files in Google Drive](https://workspaceupdates.googleblog.com/2023/04/set-default-label-values-for-files-in.html) 
- [Google Workspace Updates Blog: Export log data in near-real time to BigQuery](https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html)
