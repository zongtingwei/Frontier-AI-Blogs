# Gmail API: New endpoints for settings

Source: https://workspaceupdates.googleblog.com/2016/07/gmail-api-new-endpoints-for-settings.html

*(Cross-posted on[Google Apps Developer Blog](http://googleappsdeveloper.blogspot.com/2016/07/gmail-api-new-endpoints-for-settings.html))*


Posted by [Brandon Jewett-Hall](https://plus.sandbox.google.com/+BrandonJewettHallGoogle), *Software Engineer, Gmail* and [Wesley Chun](http://google.com/+WesleyChun)*, Developer Advocate, Google Apps*

If you've been pining for a way to update your users' email signatures with a different inspirational quote each day or enable "Out of Office" auto-replies when their calendars are marked as busy, then you're in luck. Today, we're extending the [Gmail API](https://developers.google.com/gmail/api/) with new endpoints for managing settings. These new endpoints cover the following features:

- Filters
- Forwarding addresses and auto-forwarding
- IMAP and POP settings
- Send-as aliases
- Signatures
- Vacation responder

With this update, we're equipping developers with some new tools that have never been available in any previous Google API. These include the ability to:

- Retrieve and update signatures for send-as aliases
- Configure forwarding to external addresses
- Configure send-as aliases that send mail through external providers
- Use HTML in vacation messages
- Manipulate settings for gmail.com accounts

Over time we'll continue to expand the API with additional settings features such as support for managing mailbox delegates, so stay tuned for more announcements.

**Get started now**

Most of the settings endpoints are available for any Google Apps or Gmail account, but a few sensitive operations, such as modifying send-as aliases or forwarding, are restricted to [service accounts with domain-wide authority](https://developers.google.com/identity/protocols/OAuth2ServiceAccount#delegatingauthority). See the [reference docs](https://developers.google.com/gmail/api/v1/reference/) for more details and to get started.

**What about the existing Email Settings API in the Admin SDK?**

This update to the Gmail API effectively replaces the older [Email Settings API](https://developers.google.com/admin-sdk/email-settings/), so we're also announcing its deprecation today and will turn it down fully on **July 7, 2017**. We've put together a [migration guide](https://developers.google.com/gmail/api/guides/migrate-from-email-settings) to assist clients in porting their existing integrations over to their newer counterparts in the Gmail API. If you have any issues, check out the [gmail-api](http://stackoverflow.com/questions/tagged/gmail-api) tag on StackOverflow.

We look forward to seeing what you build with these new features in the Gmail API!


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**Launch release calendar**](https://apps.google.com/whatsnew/calendar/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
