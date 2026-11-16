# Increased account security via OAuth2 token revocation

Source: https://workspaceupdates.googleblog.com/2015/12/increased-account-security-via-oauth2.html

In an effort to further increase account security for Google Apps users, a recent change has been made to our [security policy](https://support.google.com/a/answer/60762), whereby OAuth2 tokens issued for access to certain products will now be revoked when a user's password is changed. For example, if a user loses their device, and changes their Google password, their mail and other data will stop syncing to that device when the password is reset.


Token revocation itself is not a new feature, as users have always had the ability to revoke access to applications in [Security Checkup](https://security.google.com/settings/security/secureaccount), and admins have always had this ability in the Google Apps Admin console. This change in our security policy will simply automate the token revocation process. 


*What products are impacted?*

Some applications that use the OAuth2 authentication method will stop accessing data upon password reset until a new OAuth2 token has been granted by the user by re-authenticating with their Google account username and password. This includes Gmail, Google Calendar, Google Apps Sync for Microsoft Outlook (GASMO), and applications that use certain Google APIs. 


For a list of impacted data endpoints and scopes, and any known products that may not sync properly following the policy change, please check out the [Help Center](https://support.google.com/a/answer/6328616). 


In the future, we plan to expand the list of Google products and scopes for which tokens will be revoked upon password change, and will provide more details as they become available.


*How will this impact Google Apps users?*

If you have a corporate policy that requires your end users to change their passwords periodically, we recommend letting them know that they will also have to re-authenticate on their mobile devices, or any applications that they may be using to access Google Apps.


All password changes, such as an end user changing a password, or an admin changing the password on behalf of the end user―or even using tools such as [Google Apps Password Sync](https://support.google.com/a/answer/2611859) or other Directory API client applications―will result in OAuth2 tokens being revoked.



**Launch Details** 

\*Note: this launch was [cancelled](http://googleappsupdates.blogspot.com/2016/02/update-increased-account-security-via.html) for Google Apps customers in Feb 2016. A revised launch was [announced](http://googleappsupdates.blogspot.com/2016/09/update-increased-account-security-via.html) on Sept 21, 2016. 

*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
