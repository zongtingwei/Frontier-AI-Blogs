# Updated version (v1.6) of Google Apps Password Sync (GAPS) 

Source: https://workspaceupdates.googleblog.com/2016/07/updated-version-v16-of-google-apps.html

Google Apps Password Sync (GAPS) version 1.6 is now available for download:


**What’s New**


- Added support for Windows Server Core 2008 and 2012 installations. 
- Added [Service Account support](https://support.google.com/a/answer/2611842) for Google Apps authentication. This is required for Core Server installations and is optional on non-Core Server installations.
- GAPS can now be installed and configured from the command line. 
- LDAP configuration can now use the GAPS service security context removing the need to provide Active Directory administrator credentials. 
- Improved error messages in the configuration wizard. 
- Added crash reporting. These are stored on the GAPS server and not transmitted to Google.
- Windows Server 2003 is no longer supported. 


**What’s Fixed**


- The GAPS UI now correctly displays an egg timer icon while performing tasks triggered by other actions such as the user pressing the Previous, Next and Authorize Now buttons. 
- GAPS will retry network timeouts and 5xx server errors encountered when trying to refresh its OAuth access token. 
- Users who are not Windows domain admins can no longer start the GAPS configuration wizard. Previously, they could open the wizard but receive an error when trying to save the configuration. 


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


[**Launch release calendar**](https://apps.google.com/whatsnew/calendar/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
