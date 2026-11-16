# Updates to Admin console to always show the latest data, “date picker” being removed

Source: https://workspaceupdates.googleblog.com/2017/04/updates-to-admin-console-to-always-show-latest-date-date-picker-removal.html

Update: This launch has been updated to *Extended rollout* (potentially longer than 15 days for feature visibility)


This week's Admin console release changes the default behavior of the **Highlights, Aggregate Reports,** and **Security** reports in the Admin console to always show the latest available metrics for each data source. Before, these reports were filtered on a default date in the past that contained *the first complete set of reports*, which may have included delayed metrics even when more up to date information was available. Going forward, we’ll remove the date picker and always show you the latest available metrics and notify you when metrics are delayed.

**Benefits:**

- Under the Highlights section, you can now see the latest data for each metric.
- Under Apps Usage, Document Link Shared Status, User Status, Storage, and Security Reports, we’ll display “Latest data available for: ” for the relevant metric when you hover over the metric.
- A '\*' symbol may appear next to stale metric values under each section, indicating when data may be delayed compared to other metrics in the same section.

**FAQ:** 


- **Does this change affect the Reporting API?** 
No, the Reporting API is not affected by this change. We will notify you of any future API changes.
- **If the 'date picker' is removed, will I lose the ability to review results from the "last month" in the Highlights report?** 
No, the drop down to view the "last 7 days", "last month", "last 6 months" (screenshot) will continue to function as it does today. Docs reporting data was often delayed (3+ biz days), so many customers were confused or didn't realize that using the date picker didn't allow them to see more recent data than what was actually available in the system - it gave them a false sense of control over the data. The new reporting heading explicitly states "latest data available", which more accurately exhibits the data that is actually available. Admins can always search for data for a specific date range (historical) using the Reports API.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgKS3qDNQabcTGnTp8Sd4kW97nR60jQfybxHn_fqCN1iaj8-zLf-fB0Fgb9i8LhHodb0Xautvf11LNrTrDhf279x1-hY0kYNd5gwOo0X3gz1JTyrdBj-fnInYglNCIT3Spo3dKUOXyxrjg/s640/Admin+console+Reporting.png) Click this image to enlarge




**Launch Details**

*[Release track](https://support.google.com/a/answer/172177):* 

Launching to both Rapid release and Scheduled release on April 19


*[Editions](https://support.google.com/a/answer/7126147):*

Available to all G Suite editions


*Rollout pace:* 

Extended rollout (potentially longer than 15 days for feature visibility)


*Impact:* 

Admins only


*Action:* 

Admin action suggested/FYI


**More Information**

[Help Center](https://support.google.com/a/answer/4579578)



**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
