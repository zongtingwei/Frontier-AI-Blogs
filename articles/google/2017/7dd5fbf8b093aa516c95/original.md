# Update: Refreshing the Google Accounts login page

Source: https://workspaceupdates.googleblog.com/2017/04/update-refreshing-google-accounts-login.html

We previously [announced](https://gsuiteupdates.googleblog.com/2017/04/refreshing-google-accounts-login-page.html) that a new Google Accounts login page, aimed at giving users an improved experience to sign in to their accounts across devices, would start slowly rolling out on April 5, 2017.


Based on customer feedback, we’ve decided to push the start of that rollout back to April 10, 2017, so we can further clarify how this change will impact G Suite customers.


**What’s changing for all G Suite customers**

The Google Accounts login page will have a new look and feel, consistent across computers, phones, and tablets. The rollout will start with a small set of users on April 10 and ramp up slowly over the course of several weeks.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjjuChJKREJo7lGDIyWfA_4vahwKyc1a5EEHEJuesWmbHYleTir2J4fIeWVjHIeYU-5-Vu_EwnYmp0QPvXFhvTCpTxLc-dtdjGXpu86DsVZPsQOpxA6aVe8-dyT92w8WpI6MxBheugUXGM/s640/Accounts+1.png)


**Additional changes for customers not using a third-party SSO provider**

In addition to the design changes described above, the new Google Accounts login page will also remove the “Stay signed in” checkbox that at certain times appeared for G Suite customers who did not use a third-party SSO provider.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQouIOygGLBu83cRoybYOwRfz0OmEgwYgneIcuphh1l38yOHRFE64AdqX8T5K0p-YblYA6Z6L6IMB0O4yT6UN7NYmpp-yd8uoQIEo1hVOQOpgZ41Ud1iv1Zdm4Y6e8FfW1RCec7_UmKI8/s320/Accounts+2.png)


We learned that users didn’t fully understand the implications of interacting with the "Stay signed in" checkbox across all browsers. To mitigate confusion, we're removing the checkbox and users will remain signed in unless they specifically sign out. When using shared or public devices, we recommend using [private browsing windows](https://support.google.com/accounts/answer/2917834).


**Additional changes for customers using a third-party SSO provider when accessing third-party applications that use OAuth**


If you’re using a third-party SSO provider to access Google applications, such as Gmail, Calendar, Drive, etc., your G Suite users will <u>not</u> see any differences apart from the newly designed Google Accounts login page described above.


If you’re using a third-party SSO provider to access <u>third-party</u> applications, your G Suite users will see an additional account selection page when they log in. This page will make it clear to them which account they’re authenticating, as well as the permissions they’re granting to applications.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjNitpuo8ce7scry19p8oXT1DcN6-jOBYYWaBEdQ3U25K13J-i7TT-Lpkrb1qvZOWb1M5Q3RV0gxwXjpc1tBvyuHvghwuqNys1XCgcAXeGbCSk_OaQFjG2-5WmISoICLaEX_Ac0Y49WhOY/s640/Accounts+3.png)


Your G Suite users will be shown the account selection page either before or after being redirected to the third-party application, depending on whether they’re signed in to their browser and the specific third-party application they’re accessing. Please refer to the FAQ below for more details on when the account selection page will be shown.


Additional questions are addressed in the FAQ below.


**-- Frequently Asked Questions --**


**Does this impact G Suite customers who are using Google as their identity provider?**

If you’re a G Suite customer whose identity provider is Google, the only change you’ll see is the redesigned Google Accounts login page.


**Which third-party SSO providers are included in this launch?**

All third-party SSO providers, including Active Directory Federation Services (ADFS) SSO, will use this new Google Accounts login flow.


**When will G Suite users see the additional account selection page?**

The account selection page will not be shown in either of these cases:

- when G Suite users are accessing Google applications such as Gmail, Calendar, Drive, etc.
- if you don’t use a third-party SSO provider.

For customers using third-party SSO providers and accessing third-party applications, the account selection page will be shown in the situations below.


*If there are accounts already signed in to the browser:*

- G Suite users will simply be required to confirm the G Suite account that they would like to use **before** being redirected to the third-party SSO provider, as illustrated in the post above.


*If there are no accounts already signed in to the browser:*

- If the third-party application has set the hosted domain (“hd”) parameter, the user will be redirected to the third-party SSO provider and the account selection page will be shown with the G Suite account that is returned.
- If the third-party application has not set the "hd" parameter, the user must enter the account they would like to use prior to being redirected to the third-party SSO provider.

For more details on the “hd” parameter, please refer to the [Google Developers Blog post](https://developers.googleblog.com/2017/04/updates-to-end-user-consent-for-3rd.html) or reference the [developer documentation](https://developers.google.com/identity/protocols/OpenIDConnect#hd-param) directly.


 **Will I need to confirm my account and grant the requested permissions every time I log in to a third-party application with a third-party SSO provider?**After being prompted to confirm the correct Google account and granting the requested permissions upon initial login, only the account selection page will be shown again upon subsequent login attempts.


**Does this impact SAML-based applications where a third-party cloud application will be the service provider?**

SAML is an authentication-only protocol, and SAML apps do not ask for “extra permissions” from the user. If you have third-party SAML-based applications so that your users can use their G Suite credentials to sign in to enterprise cloud applications like Salesforce, Concur, and Zendesk, the only change resulting from this launch will be that the new account selection screen will be shown.


**How can I remove my account from the account selection page?**

G Suite accounts can be removed from the account selection page by clicking the “Remove an account” link.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhmhaa37ACY7SUFuXO86xBoRh6wkyQ4yWO1IFqTmAX-LZuvO9AZwr9m-kPk2w6aPPJ4itAhAT93sipJBgm03qvIi-7XXGy5qUaeaW0-TQi7zKljtHHJ8iTScRPJ87eNa4zq1bqezSRgLU4/s400/Accounts+4.png)


**Are all browsers impacted?**

Yes, newer versions of all supported browsers will have this change applied, including Chrome, Firefox, IE, Edge, Safari, and Opera.


Users of older browsers or those browsers that do not have JavaScript enabled will temporarily continue to see the old Google Accounts login page.


 **When will my users see these changes?**

The rollout will start on Monday, April 10, to a small set of users. It will ramp up slowly over the course of several weeks.




**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
