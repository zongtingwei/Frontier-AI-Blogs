# Easily create, delete, and rotate the X.509 certificates used with your SAML apps

Source: https://workspaceupdates.googleblog.com/2017/08/easily-create-delete-and-rotate-x509.html

SAML uses [X.509 certificates](https://en.wikipedia.org/wiki/X.509) to ensure the authenticity and integrity of messages shared between an Identity Provider (IdP) and Service Provider (SP). These certificates are associated with your SAML applications when you first install them via the Admin console and have a five-year lifetime. When a certificate expires, a user can’t sign in to the associated application using [SAML-based SSO](https://support.google.com/a/topic/6194927).


To change an application’s existing certificate (e.g. because it’s about to expire or has been compromised in some way), an admin needs to “rotate” it. Traditionally, you could do this with help from Google Support. Today, we’re giving you the ability to do so on your own in the Admin console, where you can easily view certificates in use, identify those about to expire, create new ones, and assign them to applications.


Please note that only [super admins](https://support.google.com/a/answer/2405986) will be able to view the expiration status of SAML certificates and take action on them.


To learn more about SAML certificate rotation and how to manage certificates, please visit the [Help Center](https://support.google.com/a/answer/7394709).


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions


*Rollout pace:*

Gradual rollout (up to 15 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Using SAML to set up federated SSO](https://support.google.com/a/topic/6194927)

[Help Center: Maintain SAML certificates](https://support.google.com/a/answer/7394709)


**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
