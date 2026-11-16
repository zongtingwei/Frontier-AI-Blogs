# Increased visibility and control with OAuth token audit reporting

Source: https://workspaceupdates.googleblog.com/2014/11/increased-visibility-and-control-with.html

Currently, people using Google Apps can authorize any third party mobile or web application which supports login with a Google Apps account using OAuth to read their account data (e.g. Contacts, Calendar, Drive files, etc) to integrate with Google Apps. Each authorization grants an access token, which is then logged in the Apps Admin console. Previously, Admins could review the current state of OAuth tokens granted by people within their domain using the [security tab](https://support.google.com/a/answer/2537800?hl=en), but could not access the change logs of authorized and revoked tokens.


With this launch, we are adding a new audit report that allows admins to view ‘authorize’ and ‘revoke’ events for OAuth tokens within the Admin console **Reports** section and the [Reports API](https://developers.google.com/admin-sdk/reports/v1/guides/manage-audit-tokens). Admins can use this new audit report to find out what new apps have been installed by individual users and, if needed, can revoke access using the [security tab](https://support.google.com/a/answer/2537800?hl=en). This improves admin visibility and control over access of third party apps by users in their domain.

In addition, admins can use the

[Reports API to set up a push notification](https://developers.google.com/admin-sdk/reports/v1/guides/push)for

[oAuth 'authorize' and 'revoke' events](https://developers.google.com/admin-sdk/reports/v1/reference/activity-ref-appendix-a/token-event-names), generating an alert when a certain event happens. Optionally, admins can also

[revoke data grants using the Directory API](https://developers.google.com/admin-sdk/directory/v1/reference/tokens).

To access the OAuth audit reports in Admin console, click on Reports -> Audit -> Token.  **Release track:**

Rapid release and Scheduled release


For more information:

[Help Center](https://support.google.com/a/answer/6124308)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**whatsnew.googleapps.com**](http://whatsnew.googleapps.com/)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://fusion.google.com/add?source=atgs&feedurl=http%3A//feeds.feedburner.com/GoogleAppsUpdates)
