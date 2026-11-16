# More control over which Apps Script projects can run in your organization

Source: https://workspaceupdates.googleblog.com/2018/08/apps-script-projects.html

You can already control the Apps Script projects that run in your organization using the [G Suite API permissions settings](https://support.google.com/a/answer/7281227) located in the Admin console (at *Security > API Permissions*). Using these settings, you can block applications that request access to certain APIs—unless you’ve specifically whitelisted them. App Maker apps, add-ons, and scripts that request certain OAuth scopes (like Gmail, Calendar, Drive, etc.) are just some of the Apps Scripts projects that these settings control.


Now you can also control access to projects that request the following scopes: - **Apps Script Runtime** - Control access to projects that request certain high-risk scopes specific to Apps Script projects (e.g. UrlFetch, Container UI).
- **Apps Script API** - Control access to any project (e.g. Apps Script, GCP, AWS, etc.) that requests scopes for [Apps Script API](https://developers.google.com/apps-script/api/) (e.g. Manage Projects, Manage Deployments).



![API Permissions New G Suite API permissions in Admin console: Apps Script Runtime and Apps Script API](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjjmZxeZ6BLgkfJA2TR64NTvS-X6vn4-Eo8Df6QofODiMsue6fOPSJQ17ODXsjnaDPfEY_JQSx1Oo-CvBDc__cj3cfmI4nDhbzY1c1BRERDRY7G6rfRNagvTOBx8m9lFwYbx-VVaxUIFxA/s640/API+Permissions.png)


See the Help Center for [instructions on whitelisting connected apps](https://support.google.com/a/answer/7281227).


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions


*Rollout pace:*

Full rollout (1–3 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Whitelisting connected apps](https://support.google.com/a/answer/7281227)


[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
