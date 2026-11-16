# New version of Google Apps Sync for Microsoft Outlook released and new Global Address List functionality

Source: https://workspaceupdates.googleblog.com/2010/04/new-version-of-google-apps-sync-for.html

Version 1.8 of the Google Apps Sync for Microsoft Outlook plugin has been released with the following new features:

\- New sync-status interface. This new interface provides progress indicators for address book, contacts, calendar, and email

\- Support for sharing read-only calendars

\- The option to cancel import

We have also started updating users of Google Apps Sync for Microsoft Outlook with access to their domain's Global Address List (GAL). This list contains, users, groups, and contacts uploaded through the shared contacts API. It will also include name, email address, and telephone number (support for additional data is in development). The GAL, which will be updated automatically, will also be searchable within Outlook and available offline. Users who had not previously configured a GAL will automatically receive the latest data. Please note any changes to the GAL itself can take up to 24hrs to be in effect.

This GAL supersedes the previous Global Address List functionality, which required that the domain admin deploy a static XML file to each user's computer and configure a registry key. If domains wish to switch from their previous GAL to this new automatically generated and updated GAL, they may do so by removing the registry key they previously set, or setting a new registry key: HKEY\_CURRENT\_USER\Software\Google\Google Apps Sync\AddressBookSync

Value:

Value name: DynamicGal

Value data: 1

Value type: DWORD

**Editions included:**

Premier and Education Editions

**Languages included:**

US English

**For more information:**

[http://www.google.com/support/a/bin/answer.py?hl=en&answer=153463](http://www.google.com/support/a/bin/answer.py?hl=en&answer=153463)

[Download Page](https://tools.google.com/dlpage/gappssync)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://fusion.google.com/add?source=atgs&feedurl=http%3A//feeds.feedburner.com/GoogleAppsUpdates)
