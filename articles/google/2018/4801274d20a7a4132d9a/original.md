# Email Settings API to be shut down on October 16, 2019

Source: https://workspaceupdates.googleblog.com/2018/10/email-settings-api-shutdown.html

In 2016, we [announced](https://gsuite-developers.googleblog.com/2016/07/gmail-api-new-endpoints-for-settings.html) the deprecation of the [Email Settings API](https://developers.google.com/admin-sdk/email-settings/) in the Admin SDK and encouraged people to use the [Gmail API](https://developers.google.com/gmail/api/) instead. This is a reminder that we’re planning to turn down the Email Settings API on October 16, 2019, at which point any requests to the API will fail.


We recommend using the Gmail API, which has [replacements for most Email Settings API endpoints](https://developers.google.com/gmail/api/guides/migrate-from-email-settings). This includes the ability to manage [Gmail delegate settings](https://gsuiteupdates.googleblog.com/2018/10/gmail-api-delegate-access.html), which just launched earlier this month.


Please note that the [Web Clips](https://developers.google.com/admin-sdk/email-settings/#manage_web_clips) and [General Settings features](https://developers.google.com/admin-sdk/email-settings/#manage_general_settings) don’t have replacements in the Gmail API; a replacement for the [Language Settings](https://developers.google.com/admin-sdk/email-settings/#manage_language_settings) feature is planned for Q1 2019.


If you haven’t done so already, we suggest migrating to the Gmail API as soon as possible. You can [use this guide to help you transition](https://developers.google.com/gmail/api/guides/migrate-from-email-settings).


**More Information**

[Gmail API Guide: Migrating from the Email Settings API](https://developers.google.com/gmail/api/guides/migrate-from-email-settings)



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
