# Disabling support for SSLv3 and RC4 for Gmail SMTP in 30 days

Source: https://workspaceupdates.googleblog.com/2016/05/disabling-support-for-sslv3-and-rc4-for.html

Last September, we [announced](https://security.googleblog.com/2015/09/disabling-sslv3-and-rc4.html) plans to no longer support two very old security systems called SSLv3 and RC4. As mentioned in Adam Langley’s announcement, these systems are no longer secure and pose a risk to those still using them:


SSLv3 has been [obsolete](https://tools.ietf.org/html/rfc2246) for over 16 years and is so full of known problems that the Internet Engineering Task Force (IETF) has decided that it [must no longer be used](https://tools.ietf.org/html/rfc7568). RC4 is a 28-year-old cipher that has done remarkably well, but is now the subject of [multiple attacks](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/vanhoef) at security conferences. The IETF has decided that RC4 also warrants a statement that it too [must no longer be used](https://tools.ietf.org/html/rfc7465).


Because of these issues, **after June 16, 2016**, we will disable both SSLv3 and RC4 support at Google’s SMTP servers and on Gmail’s web servers.


**If you are still using SSLv3 or RC4:** 

- Most organizations on Google Apps have already stopped using SSLv3 and RC4; however, if you are still on these older systems, we recommend reviewing the [suggested actions](https://security.googleblog.com/2015/09/disabling-sslv3-and-rc4.html) in the Security Blog announcement and updating to modern TLS configurations.
- Some common systems that may still be using SSLv3: inbound/outbound gateways, third-party emailers, and systems using SMTP relay.

After this change, servers sending messages via SSLv3 and RC4 will no longer be able to exchange mail with Google’s SMTP servers, and some users using older and insecure mail clients won't be able to send mail.



**Launch Details**

*Release track:* 

Launching to both Rapid release and Scheduled release


*Rollout pace:* 

Gradual rollout (potentially longer than 3 days for feature visibility)


*Impact:* 

Admins only


*Action:* 

Admin action required for domains using SSLv3 and RC4 for Gmail SMTP


**More Information**

[Disabling SSLv3 and RC4](https://security.googleblog.com/2015/09/disabling-sslv3-and-rc4.html)

*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
