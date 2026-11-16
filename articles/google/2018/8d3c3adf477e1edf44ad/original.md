# Protect your users with the latest G Suite login challenge: employee ID

Source: https://workspaceupdates.googleblog.com/2018/07/employee-id-login-challenge-g-suite.html

We’re always looking for new ways to keep your users’ accounts secure and your organization’s data safe. As part of that effort, users may now be asked to [verify their identity](https://support.google.com/a/answer/6002699) by providing their employee ID when they sign in to their G Suite account. This will better protect your users from hijacking attempts, as employee IDs are more difficult to guess and phish than many types of identity challenges.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgeQN_oMb8rwkVIV_opyeX4YGa9BumKv_BsYRsED7RlW_6IW6In5r-zdtKe_TetDncC_zWJ2DsmbW9H2ebu9ClW2KWbydmyr3V62wLVRQWzWXSYBYfIpuH8EvEj-Aq5GZmbhGv1qD5fgmU/s400/Employee+ID+Login+Challenge.png)


**Activate the employee ID login challenge**

The employee ID login challenge can only be deployed in domains where a G Suite admin has provided that ID information for their users. You can do this in one of three ways:


1. [Upload employee IDs](https://support.google.com/a/answer/40057) directly into the Admin console.
2. [Use Google Cloud Directory Sync](https://support.google.com/a/answer/106368) to pull employee IDs from Microsoft Active Directory or an LDAP server.
3. [Use the G Suite Admin SDK Directory API](https://developers.google.com/admin-sdk/directory/v1/reference/users) to populate the “externalIds\[\].type” “organization” field with employee IDs.


Once you’ve added this employee ID information, you can turn on the login challenge from the Admin console (*Security > Login challenges > Use employee ID to keep my users more secure*). Note that the employee ID login challenge is OFF by default.


Check out the Help Center for more information on [how to add an employee ID as a login challenge](https://support.google.com/a/answer/9022736).


**Notify your users**

If you choose to activate this login challenge, we recommend letting your users know where they can find their employee ID and that they may be asked for it when they sign in to their G Suite account. If they’d prefer to verify their identity another way, they should [update their phone number and recovery email address](https://support.google.com/accounts/answer/183723).


Please note that this login challenge will not be presented to any user with two-step verification enabled.


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions


*Rollout pace:*

Full rollout (1–3 days for feature visibility)


*Impact:*

Admins and end users


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Verify a user’s identity with a login challenge](https://support.google.com/a/answer/6002699)

[Help Center: Add employee ID as a login challenge](https://support.google.com/a/answer/9022736)



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
