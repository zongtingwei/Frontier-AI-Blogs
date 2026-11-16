# Deprecation reminder: Migrate all scripts away from OAuthConfig before July 6th, 2015

Source: https://workspaceupdates.googleblog.com/2015/05/deprecation-reminder-migrate-all.html

OAuth is the de facto standard for authorization today and used by most modern APIs. To assist with connecting Apps Script to OAuth-protected APIs, we recently created two new open source libraries: [OAuth1 for Apps Script](https://github.com/googlesamples/apps-script-oauth1) and [OAuth2 for Apps Script](https://github.com/googlesamples/apps-script-oauth2). These libraries replace and extend the capabilities of the UrlFetch service's limited [OAuthConfig](https://developers.google.com/apps-script/reference/url-fetch/o-auth-config) class.


All Google APIs (Google Calendar, Google Drive, etc.) [stopped supporting](http://googleappsdeveloper.blogspot.com/2015/03/changes-to-oauth-in-apps-script.html) OAuth1 (and by extension OAuthConfig) on April 20th, 2015. Scripts using these APIs should have been migrated to the OAuth2 for Apps Script library or the API’s equivalent Advanced Service.


On **July 6th, 2015\***, we will go one step further and shut down the OAuthConfig class completely. This means that if you have scripts that still use OAuthConfig to connect to APIs, you will need to [update your code](https://developers.google.com/apps-script/migration/oauth-config) to use the [OAuth1 for Apps Script](https://github.com/googlesamples/apps-script-oauth1) library before July 6th, 2015.


**Release track:**

Rapid release and Scheduled release


\*Note: this date was changed to July 6, 2015 from June 26, 2015 on June 10, 2015.


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
