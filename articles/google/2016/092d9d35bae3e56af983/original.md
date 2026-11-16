# Saying goodbye to OAuth 1.0 (2LO)

Source: https://workspaceupdates.googleblog.com/2016/04/saying-goodbye-to-oauth-10-2lo.html

*Posted by Vartika Agarwal, Technical Program Manager, Identity & Authentication, and[Wesley Chun](http://google.com/+WesleyChun), Developer Advocate, Google*

*(Cross-posted on[Google Apps Developer Blog](http://googleappsdeveloper.blogspot.com/2016/04/saying-goodbye-to-oauth-10-2lo.html))* 

As we indicated

[several years ago](https://developers.googleblog.com/2012/04/changes-to-deprecation-policies-and-api.html?utm_campaign=identity_deprication_oauth1.0_042016&utm_source=appdev&utm_medium=blog), we are moving away from the

[OAuth 1.0](https://developers.google.com/identity/protocols/OAuth_ref?utm_campaign=identity_deprication_oauth1.0_042016&utm_source=appdev&utm_medium=blog)protocol in order to focus our support on the current OAuth standard,

[OAuth 2.0](https://developers.google.com/accounts/docs/OAuth2?utm_campaign=identity_deprication_oauth1.0_042016&utm_source=appdev&utm_medium=blog), which increases security and reduces complexity for developers.

[OAuth 1.0 (3LO)](https://developers.googleblog.com/2015/04/a-final-farewell-to-clientlogin-oauth.html?utm_campaign=identity_deprication_oauth1.0_042016&utm_source=appdev&utm_medium=blog)\* was shut down on April 20, 2015. During this final phase, we will be shutting down OAuth 1.0 (2LO) on

**October 20, 2016**. The easiest way to

[migrate to the new standard](https://developers.google.com/identity/protocols/OAuth_ref?utm_campaign=identity_deprication_oauth1.0_042016&utm_source=appdev&utm_medium=blog#migrating-from-two-legged-oauth-10-to-two-legged-oauth-20)is to use

[OAuth 2.0 service accounts with domain-wide delegation](https://developers.google.com/identity/protocols/OAuth2ServiceAccount#delegatingauthority).

If the migration for applications using these deprecated protocols is not completed before the deadline, those applications will experience an outage in their ability to connect with Google, possibly including the ability to sign-in, until the migration to a supported protocol occurs. To avoid any interruptions in service for your end-users, it is critical that you work to migrate your application(s) prior to the shutdown date.

With this step, we continue to move away from legacy authentication/authorization protocols, focusing our support on modern open standards that enhance the security of Google accounts and that are generally easier for developers to integrate with. If you have any technical questions about migrating your application, please post them to Stack Overflow under the tag

[google-oauth](http://stackoverflow.com/questions/tagged/google-oauth).

\*3LO stands for 3-legged OAuth: there's an end-user that provides consent. In contrast, 2-legged (2LO) doesn’t involve an end-user and corresponds to enterprise authorization scenarios such as enforcing organization-wide policy control access.

*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
