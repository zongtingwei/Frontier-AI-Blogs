# Session length controls for domains using SAML

Source: https://workspaceupdates.googleblog.com/2018/04/session-length-controls-saml-domains.html

Update (April 24, 2018): Please note that this post has been updated with new instructions for replicating previous behavior.





In March, we [introduced](https://gsuiteupdates.googleblog.com/2018/03/control-session-length.html) a setting that allows G Suite Business, Enterprise, and Education admins to [specify the duration of web sessions](https://support.google.com/a/answer/7576830) for Google services (e.g. four hours, seven days, or infinite). At the time, this setting only applied to domains where Google was responsible for the login (i.e. where Google was the Identity Provider). We’re now extending the reach of this setting and making it applicable in domains that federate to another Identity Provider (IdP) using SAML.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiJSAN2sncwQBEbJ6Jsn__JBnQRNJOkKtcdarzqqmaD8m0Yc-_XGuANnvRKOCSRiIkMY_RJEs9CeT8mS54xrOm5geD4JJ7Unshi-Lp1iwimrg5SQsQjvHj7fupL2OjdzyiAQWR3dM5dUVk/s640/Session+control.png)


Note that these settings apply to all desktop web sessions, as well as [some mobile browser sessions](https://support.google.com/a/answer/7576830). Native mobile apps, like Gmail for Android and iOS, aren’t impacted by these settings.


**Removing session-based cookies on May 7th, 2018**


In the past, in order to give more control over session lengths to a G Suite customer’s preferred IdP, we set cookies for sessions created by federating to another IdP via SAML as transient, or session-based. These cookies were intended to expire whenever the browser was closed, meaning the user would be redirected to their primary IdP whenever they reopened the browser and visited a Google site.


Over time, however, this behavior has become increasingly inconsistent across browsers. We believe that G Suite admins are better served by explicit session length controls, like the ones we just launched. Unlike session cookies, these controls are respected regardless of the user’s browser.


With this in mind, we’ll be removing session-based cookies for G Suite customers who federate to another IdP via SAML on <u>May 7th, 2018</u>. Please consider [setting a custom session length](https://support.google.com/a/answer/7576830) for your organization if your workflows depend on it.


**Replicating previous behavior**


If it’s critical to replicate the previous behavior, where all sessions expired when a browser was closed, you can change the browser settings on impacted machines to delete all local data when the browser is exited. Instructions to configure this on Chrome can be found [here](https://support.google.com/chrome/a/answer/2657289#ephemeralmode). To deploy this policy on multiple machines, use [Chrome policies](https://support.google.com/chrome/a/answer/187202) to configure ephemeral mode. 


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to G Suite Business, Enterprise, and Education editions only


*Rollout pace:*

Gradual rollout (up to 15 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Set up session length for Google services](https://support.google.com/a/answer/7576830)


[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
