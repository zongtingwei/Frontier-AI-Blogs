# More reliable refreshes for complex BigQuery queries in Connected Sheets

Source: https://workspaceupdates.googleblog.com/2026/12/more-reliable-refreshes-for-complex-BigQuery-queries-in-Connected-Sheets.html

Connected Sheets now reuses running and recently completed BigQuery queries across manual and scheduled refreshes, making it easier to work with large datasets and complex queries in Google Sheets.

Previously, if a BigQuery query in Connected Sheets took longer than 30 minutes to finish, the refresh timed out in Sheets and clicking **Refresh** started a new BigQuery job from the beginning. With this update:

- **Check status on long-running manual refreshes:** When a query takes longer than 30 minutes, the timeout message in Sheets now includes a **Check status** button. Selecting this reconnects to the existing BigQuery job and automatically loads the results upon completion without starting a duplicate query.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgkAPMmMEkMS5apQHbmWRmZI8VrvRMU0IlMqmsDYH_hhYiiMWzdWS95wd0orRCbSsQe80hF5CuP7eEoraPn-LvWeQkoGrGT1mrUuQqQe4YPWoguH5lJ3Nfr7yE4H6rcpK9wQZQvIS3MrlNNRRJmWNhAyTO3iQCIkLjb9PG-EJb8yd7K1IsxwhVPEFKI4u0/s1600/More%20reliable%20refreshes%20for%20complex%20BigQuery%20queries%20in%20Connected%20Sheets%20-%207420.png) | 

- **Automatic query reuse for scheduled refreshes:** If a scheduled refresh times out while its query is still running in BigQuery, the next scheduled run within 24 hours automatically picks up the completed results.

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users:** This feature is ON by default for new scheduled refreshes. You can manage this setting in Sheets by going to **Refresh options > Scheduled refresh > Edit > Advanced** and checking or unchecking **Reuse a query that's already running**. Visit the Help Center to [learn more about analyzing & refreshing BigQuery data in Google Sheets](https://support.google.com/docs/answer/9703214) and [fixing problems with BigQuery data in Google Sheets](https://support.google.com/docs/answer/9703001).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) started on December 15, 2026

### Availability

- Available to all Google Workspace customers with access to BigQuery in Connected Sheets

### Resources

- Google Docs Editors Help: [Analyze & refresh BigQuery data in Google Sheets using Connected Sheets](https://support.google.com/docs/answer/9703214) 
- Google Docs Editors Help: [Fix problems with BigQuery data in Google Sheets](https://support.google.com/docs/answer/9703001)
