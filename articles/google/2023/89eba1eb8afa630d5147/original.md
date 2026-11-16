# Increased row limits in Connected Sheets for BigQuery

Source: https://workspaceupdates.googleblog.com/2023/09/increased-row-limits-in-connected-sheets.html

### What’s changing

[Connected Sheets](https://support.google.com/a/answer/9604541?hl=en)provides the power and scale of a BigQuery data warehouse in the familiar context of Google Sheets. Starting today, we’re increasing the maximum number of rows of results returned from BigQuery for pivot tables and for data extracts:

- Pivot tables have been expanded to 50,000 rows (previously 30,000)
- Data extracts have been expanded to 50,000 rows (previously 25,000)

With the increase in row limits, you can now analyze even more rows of results in Sheets from the petabytes of data in BigQuery. Additionally, we’ve made performance improvements for pivot tables and extracts in Connected Sheets, including updates to creating a pivot table, deleting an extract, cut/copy/pasting data in a pivot table, inserting a row, deleting a column, and more.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhsEPL4cBPWQUlVIb0a5g2u860pwSMRsa5Fs5M2llqMIHxmcFzfimRvjwSOHLDhd1cKKYIIB22QMseUz3a6kW_vRAEqQeac7CRCbtn93YP8N4pkvR7gAX7hAcCaa7f5gedrSajE0mrThUuTqlq7aBkjLbIgTpQKzb_ousV5rGYEuNc-rinFREVgOgfOjWc/s16000/increase%20row%20limits%20v3.gif)

### Getting started

- **Admins:** There is no admin control for this feature. Connected Sheets will be ON by default. To use it, you must have set up BigQuery for your organization and users must have access to tables or views in BigQuery. Use our Help Center to learn more [about how to set up Connected Sheets](https://support.google.com/a/answer/9604541).
- **End users:** 
- This feature will be ON by default. To use it, you must be able to use [Connected Sheets](https://cloud.google.com/bigquery/docs/connected-sheets) with BigQuery connections and have the access required to work with [pivot tables and extracts](https://support.google.com/docs/answer/9703214?hl=en).
- The default row limit for extracts is 25,000. To select a different row limit, *open the extracts editor for the extract you want to change by clicking on any cell in the extract. There you will see “Row Limit” > use the dropdown to select the new limit or type a custom limit less than or equal to 50,000 in the “Row Limit” dropdown text editor > click “Apply”.* 
- Visit the Help Center to learn more about [analyzing & refreshing BigQuery data in Google Sheets using Connected Sheets,](https://support.google.com/docs/answer/9703214?sjid=9595762293689398523-AP) [Google Sheets limitations](https://support.google.com/drive/answer/37603?hl=en&sjid=17562839937472943486-NA), and [getting started with BigQuery data in Google Sheets](https://support.google.com/docs/answer/9702507).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) with expected completion by September 15, 2023

### Availability

- Available to all Google Workspace customers and users with personal Google Accounts
