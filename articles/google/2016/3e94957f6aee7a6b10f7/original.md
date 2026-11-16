# Gradually disabling support for SSLv3 and RC4 for Gmail IMAP/POP mail clients after June 16, 2016

Source: https://workspaceupdates.googleblog.com/2016/06/gradually-disabling-support-for-sslv3.html

Last month, we [announced](http://googleappsupdates.blogspot.com/2016/05/disabling-support-for-sslv3-and-rc4-for.html) plans to no longer support two very old security systems called SSLv3 and RC4 when sending messages with Gmail SMTP, and today, we are announcing that Gmail IMAP/POP will follow suit and no longer support SSLv3 and RC4 connections after **June 16, 2016**.


Unlike Gmail SMTP, this change will be rolled out as a gradual change, where it may take longer than 30 days for users to be fully restricted from connecting to Gmail from SSLv3 or RC4 connections; however, we recommend updating your clients soon in order to avoid any potential disruption.


Please note: When given the choice, the vast majority of mail clients already favor modern TLS connections over outdated ones, so the majority of users are not affected by this change.



**Action for admins still using SSLv3 or RC4 on IMAP or POP clients:** 

- Most Google Apps customers have already stopped using IMAP or POP clients that connect to mail servers using SSLv3 and RC4. After June 16, 2016, if users attempt to connect to Gmail from mail clients using SSLv3 or RC4, they may see connection errors for short periods of time.
- If your mail clients only support SSLv3 and RC4, please update them so that they use recommended TLS configurations. See our [announcement](https://security.googleblog.com/2015/09/disabling-sslv3-and-rc4.html) from last year in the Google Security Blog to see the recommended standards for TLS clients.



After **June 16, 2016**, IMAP and POP clients using SSLv3 or RC4 will gradually no longer be able to connect with Google’s mail servers. As a more general reminder, we plan to deprecate SSLv3 and RC4 across all of Google and any other systems relying on these less secure protocols over time. We suggest proactively updating to the [recommended standards](https://security.googleblog.com/2015/09/disabling-sslv3-and-rc4.html) for TLS clients as a best practice.


Thank you for helping us keep mail safe for Google Apps users around the world.


**Launch Details**

*Release track:* 

Launching to both Rapid release and Scheduled release


*Rollout pace:* 

Gradual rollout (potentially longer than 30 days for feature visibility)


*Impact:* 

Mail clients or business software using SSLv3 or RC4 to connect to IMAP/POP


*Action:* 

Admin action required for domains using insecure TLS connections on their IMAP/POP mail clients


**More Information**

[Help Center](https://support.google.com/mail/troubleshooter/1668960)

[Disabling SSLv3 and RC4](https://security.googleblog.com/2015/09/disabling-sslv3-and-rc4.html)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
