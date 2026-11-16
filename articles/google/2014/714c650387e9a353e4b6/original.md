# Quota for Calendar API v3 now 10 times higher

Source: https://workspaceupdates.googleblog.com/2014/12/quota-for-calendar-api-v3-now-10-times.html

*Posted by[Lucia Fedorova](https://plus.google.com/+LuciaFedorova), Tech Lead, Google Calendar API*


*(Cross-posted on the[Google Developers Blog](http://googledevelopers.blogspot.ch/2014/12/quota-for-calendar-api-v3-now-10-times.html))*

At Google we like to make 10x rather than 10% improvements. In this spirit, we are increasing the default quota for the Calendar API v3 by a factor of ten, to 1 million requests per day. That means your application can support ten times as many users without any need to apply for more quota.

And if you need even more free quota, you can apply for it in the

[developer console](http://console.developers.google.com/)under APIs -> Calendar API -> Quota -> “Apply for higher quota.” We have also streamlined the process of quota handling to make sure you receive your quota as quickly as possible.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi9vdGMZLpple7QsoBUyc8osz14pJr5gJ6PK0tgGhFSWbWph401LrbPvSMDglIsp0c9ackCzgyF-dsGbq002sKNdbqcZIe7cU4XAzgoxxYcxvEWfFgJsqKv6PH4HdEsBwy9e0Efme5i7aI/s1600/Screen+Shot+2014-12-04+at+10.35.28+AM.png)

A few tips to work efficiently with your quota:

- Use [push notifications](https://developers.google.com/google-apps/calendar/v3/push) instead of polling.
- If you cannot avoid polling, make sure you only poll when necessary (for example poll very seldomly at night).
- Use [incremental synchronization](https://developers.google.com/google-apps/calendar/v3/sync) with sync tokens for all collections instead of repeatedly retrieving all the entries.
- Increase [page size](https://developers.google.com/google-apps/calendar/v3/pagination) to retrieve more data at once by using the maxResults parameter.
- Update events when they change, avoid re-creating all the events on every sync.
- Use exponential backoff for error retries.


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**whatsnew.googleapps.com**](http://whatsnew.googleapps.com/)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://fusion.google.com/add?source=atgs&feedurl=http%3A//feeds.feedburner.com/GoogleAppsUpdates)
