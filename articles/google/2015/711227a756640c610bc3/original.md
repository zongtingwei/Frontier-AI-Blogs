# Block access to less secure applications in the Admin console

Source: https://workspaceupdates.googleblog.com/2015/09/block-access-to-less-secure_15.html

Last year, as part of an initiative to enhance user security, [we encouraged developers](http://googleonlinesecurity.blogspot.com/2014/04/new-security-measures-will-affect-older.html) to switch to OAuth 2.0 if their applications used plain passwords to authenticate to Google. To further that effort, we are now giving Google Apps admins increased control over user security by allowing them to block access to [less secure applications](https://support.google.com/accounts/answer/6010255) in the Admin console (**Security > Basic Settings > Less Secure Apps Access**). Admins can change this setting at any time for their entire domains or specific organizational units.

![](https://lh5.googleusercontent.com/NWs3hamIxhJmSsiUmBD8HsqVvvSbfyx0BYWGSSjWThK9WbuI-Y8yu4iEjYkNjT81m02bfGnXNNAN5E_xAzMW8lblJUDL2fEN-1ZGPJJkAeAfcy67zGoFIMk2UPJP1XkeOw=s1600)


For existing customers, this setting in the Admin console will be checked to **allow** access to less secure apps. If an admin leaves this setting as is, less secure applications will continue to work for any existing end users who already have them configured. New end users (e.g. new hires) who want to access less secure apps will need to enable them using [an option](https://www.google.com/settings/security/lesssecureapps) on their My Account pages (under **Sign-in & security**).

![](https://lh6.googleusercontent.com/bX-VSCx0WGFVqxxZZWrnSi0LN-ZHUIGjMRqe130n4vjvWt_jyjmHpk7jlFEG2KNo9k1IQ-CQA6buCribzAB6A6FaLrzzSUKcIVW8YpT_v-9Ndv53snAfkBE1Gy1OhahivA=s1600)


If an admin decides to **block** access to less secure apps via the Admin console setting, their end users will *not* see this option on their My Account pages and will instead receive an error message when they try to access less secure apps.


Please note the following:

- If an admin chooses to block access to less secure apps by disabling the **Allow access for less secure apps** setting in the Admin console, [Google Sync/ActiveSync](https://support.google.com/a/answer/135937)―which allows users to access their Google Apps accounts from devices and apps like the Windows Phone and iOS native mail app―will no longer work.

- If an admin chooses to block access to less secure apps by disabling the **Allow access for less secure apps** setting in the Admin console, ASPs (Application-Specific Passwords) will stop working for 2SV users.


Check out the Help Center articles and FAQ below for more information. This is a gradual rollout; we recommend waiting two weeks for the changes to fully propagate and the controls to work as intended.


**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release


*Rollout pace:*

Gradual rollout (potentially longer than 3 days for feature visibility)


*Impact:*

Admins and end users


*Action:*Admin action and change management suggested/FYI


**More Information**

[Help Center: Admins](https://support.google.com/a/answer/6260879)

[Help Center: Users](https://support.google.com/accounts/answer/6010255)

[FAQ](https://support.google.com/a/answer/6260879#faq)

*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
