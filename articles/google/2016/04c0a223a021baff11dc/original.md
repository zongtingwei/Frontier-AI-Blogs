# Updated version (v1.5) of Google Apps Password Sync (GAPS)

Source: https://workspaceupdates.googleblog.com/2016/02/updated-version-v15-of-google-apps.html

Google Apps Password Sync (GAPS) version 1.5 is now available for download:


**What’s New**


- GAPS now uses the [Crypt hash function](https://developers.google.com/admin-sdk/directory/v1/reference/users/update#hashFunction) (salted SHA512 hashes instead of SHA1) when updating the password with the Directory API.
- Uses new OAuth 2.0 endpoints to authorize and refresh tokens (avoids conflict when [overriding DNS to enforce SafeSearch](https://support.google.com/websearch/answer/186669)).
- Improved feedback in the configuration UI to help diagnose issues with authorization. Improved trace logging and Windows Event Log system messages.
- Removed redundant log events for computer accounts.
- Improved diagnostic logging for authorization issues can now be found in the [service authorization logs](https://support.google.com/a/answer/2622457#manual).


Note: There is also a new version of the [GAPS support tool](https://github.com/google/gaps-support-tool/releases/tag/1.0.1) available to help you troubleshoot your GAPS installation.


**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release


*Rollout pace:*

Full rollout (1-3 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action required ([download the latest version](https://support.google.com/a/answer/2611859))


**More Information**

[Help Center](https://support.google.com/a/answer/3294747)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
