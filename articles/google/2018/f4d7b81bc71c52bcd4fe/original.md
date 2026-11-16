# Control session length for Google services on the web

Source: https://workspaceupdates.googleblog.com/2018/03/control-session-length.html

To protect your organization’s data, we automatically sign any G Suite user out of Google services they’re using on the web (like Gmail and Drive) after two weeks. We’ve heard, however, that some organizations need different durations for different use cases. For instance, if users access work data outside their corporate network, a shorter session length may be warranted. In other cases, a longer session length may be appropriate, and not requiring users to continually enter their password makes for a much better experience.


That’s why we’re giving G Suite Business, Enterprise, and Education admins the ability to [specify the duration of web sessions](https://support.google.com/a/answer/7576830) for Google services (e.g. four hours, seven days, or infinite). Unless a user logs out on their own beforehand, they’ll be automatically signed out at the end of that duration and prompted to re-enter their login credentials.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgwEn1GTUEoCnMfJfXqmpgBoHgRLVCV8SVdOSpQfvYMFsWixHKMnK4RyWkvoMdGXvhslwbRLpvdIBpUVe3e3YV5MpaCEL5aWsbcgiNGwm783pLNtFBHcxuR-_EhzPfMt6bGVzM7o_5c8Q8/s640/Session+Duration.png)


These settings apply to all desktop web sessions, as well as some mobile browser sessions. Native mobile apps, like Gmail for Android and iOS, aren’t impacted by these settings. These settings also only apply to domains where Google is responsible for the login (i.e. where Google is the Identity Provider), and not to domains that federate to another Identity Provider using SAML. Support for these domains will be added in the future.


For more information on specifying session duration for Google services, please see the [Help Center](https://support.google.com/a/answer/7576830).  


**2-step verification (2SV) frequency**


When a user logs into their G Suite account today, they’re given an option to “Remember this computer.” When this box is checked, they’re not prompted for their second factor—even if they log out of their Google session and log back in.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj2hZEhJhoTzrlDBJdMcEXLp3YnJcROoIMO4rN4s-IXdTNtXQhhM6jCJHTqLu3h6LFMtM-CAZNOR6-WtbFGOBNHIYnTtDyvBKnt72ZNg4BgNuOPFFLE9zdfb2wfSI6D1vY8d3wnIxRCaj4/s400/2SV+sign-in.png)


As part of this launch, we’re giving all admins the option to show their users this checkbox or have them presented with a 2SV challenge every time they enter their password.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgEGJBMZ_YbS6-jYAnR_kZOdL8k6-XapPSWxJWvmVKtazJ53AmgV5BMzsXsDUcUzS61Fe12n5Z9QtvLoFAMi99zSDRRE2gepouUOYlHf3xOAHyGOKvsYlkiBdw_apFwQgJRjWMpvqqzVA8/s640/2SV+Frequency.png)


When “Allow the user to trust the device at 2-step verification” is selected, the checkbox will be displayed. This is the default. When “Do not allow the user to trust the device at 2-step verification” is selected, the user will be forced to undergo a 2SV challenge every time they sign in. These settings can be found in the Admin console under *Security > Basic settings > Go to advanced settings to enforce 2-step verification*. They have no impact on users who aren’t enrolled in 2SV.


For more information on setting 2SV frequency, please see the [Help Center](https://support.google.com/a/answer/2548882).


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Session duration controls available to G Suite Business, Enterprise, and Education editions only; 2SV frequency controls available to all G Suite editions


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
