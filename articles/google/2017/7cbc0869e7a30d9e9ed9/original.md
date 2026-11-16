# Hosted S/MIME now supports advanced controls for Root Certificate Authorities (CAs)

Source: https://workspaceupdates.googleblog.com/2017/09/hosted-smime-now-supports-root-certificate-authorities.html

[Gmail’s Hosted S/MIME solution](https://security.googleblog.com/2017/02/hosted-smime-by-google-provides.html)currently requires certificates to be from certain trusted root Certificate Authorities (CAs) that meet very specific guidelines; however, a popular request from our enterprise customers has been allowing you to upload, from within the Admin Console, additional root certificates that you want Hosted S/MIME to trust. Today we’re making this possible for Gmail administrators using Hosted S/MIME.

**Accepting additional Root Certificates**

Google has a set of requirements for acceptable S/MIME encrypted messages which follow strict security guidelines; however, you may have noticed that recipients that don’t meet these requirements appear as not “trusted” and can’t be sent those messages. Once this new admin console control is available, you will be able to upload additional root certificates to ensure the email you want to have trusted by Gmail servers are designated as such for your users. For details on how to get started, see our

[Help Center article](https://support.google.com/a/answer/6374496).

Please note: While accepting additional root certificates will remove the ‘not trusted’ indicator in Gmail, we recommend evaluating current certificate best practices as

[outlined here](https://support.google.com/a/answer/7300887).

**Launch Details**

*Release track:*

Launching to both Rapid Release and Scheduled Release

*Editions:*

Available for

[G Suite Enterprise](https://support.google.com/a/answer/7284269)customers only

*Rollout pace:*

Full rollout (1–3 days for feature visibility)

*Impact:*

Admins only

*Action:*

Admin action suggested/FYI

**More Information**

[Help Center: Enable hosted S/MIME for enhanced message security](https://support.google.com/a/answer/6374496)

[Help Center: S/MIME certificate profile requirements](https://support.google.com/a/answer/7300887)

[Help Center: CA certificates trusted by Gmail for S/MIME](https://support.google.com/a/answer/7448393)

**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
