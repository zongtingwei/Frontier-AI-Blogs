# 7 ways admins can help secure accounts against phishing in G Suite

Source: https://workspaceupdates.googleblog.com/2017/09/7-ways-admins-can-help-secure-accounts.html

*(Cross-posted from[The Keyword](https://www.blog.google/products/g-suite/7-ways-admins-can-help-secure-accounts-against-phishing-g-suite))*


*Posted by Nicolas Kardas, Product Manager Gmail Security, and Sam Lugani, Security Product Marketing G Suite*

We work hard to help protect your company against phishing attacks—from using machine learning, to tailoring our detection algorithms, to building features to spot previously unseen attacks. While we block as many external attacks as we can, we continue to build and offer features designed to empower IT administrators to develop strong internal defenses against phishing.

Here are seven things we recommend admins do in G Suite to better protect employee data.

**1. Enforce 2-step verification**

Two-step verification (2SV) is one of the best ways to prevent someone from accessing your account, even if they steal your password. In G Suite, admins have the ability to

[enforce 2-step verification](https://support.google.com/a/answer/2548882). 2SV can reduce the risk of successful phishing attacks by

[asking employees for additional proof of identity](https://www.google.com/landing/2step/#tab=how-it-works)when they sign in. This can be in the form of

[phone prompts](https://support.google.com/accounts/answer/7026266), voice calls,

[mobile app notifications](https://support.google.com/accounts/answer/1066447)and more.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhz0mAYKdaBDP4kxxOzCZ7SCUAeTuPBOKLo3g88buKwYhTfk3g3rNp2eeaVbl8Xwz_AzvsiscE0vD3NyealhTxrz3-U7wDCqbavRmuI0wN682XYiNft7-KX3Lh5Zp3djyv_QMFfcVrxaiA/s640/2sv.png)

G Suite also supports user-managed security keys—easy to use hardware authenticators. Admins can choose to

[enforce the use of security keys](https://support.google.com/a/answer/2537800#seckey)to help reduce the risk of stolen credentials being used to compromise an account. The key sends an encrypted signature and works only with authorized sites. Security keys can be deployed, monitored and managed directly from within the Admin console.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEilStcsf-eiBSSCkGC3RuoDWbmMO7E2CCMH9zpImmBrI8EQO7poTBnAmpTFTHs80Z6zN-FgL5whAKDOKv-NpY4-Tc8ZA8g8gYvBtr-dD1tiEsOudiTTE82FIatXxK6TgdNZEYHaWJI0260/s640/security-key.png)

**2. Deploy Password Alert extension for Chrome**

The

[Password Alert](https://chrome.google.com/webstore/detail/password-alert/noondiphcddnnabmjcihcjfbhfklnnep?utm_source=gmail)chrome extension checks each page that users visit to see if that page is impersonating Google’s sign-in page and notifies admins if users enter their G Suite credentials anywhere other than the Google sign-in page.

Admins can

[enforce deployment of the Password Alert Chrome extension](https://admin.google.com/AdminHome#ChromeAppDetails:appId=noondiphcddnnabmjcihcjfbhfklnnep&appType=CHROME)from the Google Admin console (Device management > App Management > Password Alert)—just sign in and get started. You should check “Force installation" under both “User Settings” and “Public session settings.”

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEikAWQzIwdUPVVVixFlLXnfzl6qWAQtx3hB8gkjt2tme8jR6D7Y7ir-_am8xvczzYPK2PLgr5c3YIGBJefQQuxtBKxIektV3RtcgYkoAOaTzMvMIR87tYpjFNZ8BFpOUEzMskGrNZNA6QY/s640/password-alert.png)

Admins can also

[enable](https://support.google.com/a/answer/6197480?hl=en)password alert auditing, send email alerts and enforce a password change policy when G Suite credentials have been used on a non-trusted website such as a phishing site.

**3. Allow only trusted apps to access your data**

Take advantage of

[OAuth apps whitelisting](https://support.google.com/a/answer/7281227)to specify which apps can access your users’ G Suite data. With this setting, users can grant access to their G Suite apps’ data only to whitelisted apps. This prevents malicious apps from tricking users into accidentally granting unauthorized access. Apps can be whitelisted by admins in the

[Admin console under G Suite API Permissions](https://support.google.com/a/answer/7280976?hl=en).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgc0boiwl5K3zjMtJLiyDgbSavEOZveQ30f2-cfyenqKIBlY5Q4exkwlfTttyA6yzXzvhq3o8_J87N8RUYo_E9J2Mrf-JTrSxldAPy61ENk8zRWG6Px4yteM2jUl0_GeZTD9ovtFJBSX-4/s640/api-permissions.png)

**4. Publish a DMARC policy for your organization**

To help your business avoid damage to its reputation from

[phishing](https://support.google.com/mail/answer/8253)attacks and impersonators, G Suite follows the

[DMARC](https://support.google.com/a/answer/2466580)standard. DMARC empowers domain owners to decide how Gmail and other participating email providers handle unauthenticated emails coming from your domain. By defining a policy and turning on

[DKIM email signing](https://support.google.com/a/answer/180504?hl=en), you can ensure that emails that claim to be from your organization, are actually from you.

**5. Disable third-party email client access for those who don’t need it**

The Gmail clients (

[Android](https://play.google.com/store/apps/details?id=com.google.android.gm&hl=en),

[iOS](http://redirect.viglink.com/?format=go&jsonp=vglnk_150395561546611&key=3398740902e69bebff28e573e9cf33ab&libId=j6woc9cw010021b4000DAb6mprwq3&loc=http%3A%2F%2Fwww.macworld.com%2Farticle%2F3138457%2Fiphone-ipad%2Fgoogle-updates-gmail-for-ios-to-be-more-like-inbox.html&v=1&out=http%3A%2F%2Fbuy.geni.us%2FProxy.ashx%3FTSID%3D14156%26GR_URL%3Dhttps%253A%252F%252Fitunes.apple.com%252Fus%252Fapp%252Fgmail-email-from-google%252Fid422689480%253Fmt%253D8&ref=https%3A%2F%2Fwww.google.com%2F&title=Google%20updates%20Gmail%20for%20iOS%20to%20be%20more%20like%20Inbox%20%7C%20Macworld&txt=Gmail%E2%80%99s%20iOS%20app),

[Web](https://mail.google.com/)) leverage Google

[Safe Browsing](https://safebrowsing.google.com/)to incorporate anti-phishing security measures such as disabling suspicious links and attachments and

[displaying warnings](https://gsuiteupdates.googleblog.com/2017/08/anti-phishing-security-checks-in-gmail.html)to users to deter them from clicking on suspicious links.

By choosing to

[disable POP and IMAP](https://support.google.com/a/answer/105694?hl=en),

[Google Sync](https://support.google.com/a/answer/135937)and

[G Suite Sync for Microsoft Outlook](https://support.google.com/a/answer/148484), admins can ensure that a significant portion of G Suite users will only use Gmail clients and benefit from the built-in phishing protections that they provide. Additional measures include enabling OAuth apps whitelisting to block third-party clients as suggested earlier in the blog.

Note: all third-party email clients, including native mobile mail clients, will stop working if the measures outlined above are implemented.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhOjrGCN1B6omqYj4HVdgd81JneKVayv-IQcZinEgl2jrzGmK6UBID1qxbwX0TakOMDoVRKU-3WpoEu0hFJSjCYfwxaiBovelIowALjn9sC4rcZfXEWyw2bbLUXDqfvSutkYvmSR-yuEgQ/s640/end-user-access.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUE0-C56N-fYrCi5bY3cVSHZFHzEqUbZaKkWKkrH3B0B6aNwurpm8Kl-4d6n8vRG62dLpE5Pew3PCs-uBcuzNfV2pjBK2fXQQAL9q4giPzZywounq5dcHOn8LnKdicvZive211cegntZc/s400/Screen+Shot+2017-09-07+at+5.24.14+PM.png)

**6. Encourage your team to pay attention to external reply warnings**

By default, Gmail clients (

[Android](https://play.google.com/store/apps/details?id=com.google.android.gm&hl=en),

[Web](https://mail.google.com/)) warn G Suite users if they’re responding to emails sent from outside their domain by someone they don’t regularly interact with, or from someone not in their contacts. This helps businesses protect against forged emails, from malicious actors or just plain old user-error like sending an email to the wrong contact. Educate your employees to look for these warnings and be careful before responding to unrecognized senders. Unintended external reply warnings are controlled from the

[Admin console control in the “Advanced Gmail” setting](https://support.google.com/a/answer/7380041).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDj7Co5YqoN44Imlum4scY2y9r5SD66-MZpsPY3sCOl8SRlu9IuT_A5_WQziqH8dK-6kgb-lkzHqQ9Lu94sWjmtn685H4azfGwGCj6QCSGADv5_4QpRjxsGeuZrBLZ-ZB1MJG6qndzquM/s640/external-warnings.png)

**7. Enforce the use of Android work profiles**

[Work profiles](https://support.google.com/a/answer/6328708?hl=en#work)allow you to separate your organization's apps from personal apps, keeping personal and corporate data separate. By using integrated device management within G Suite to enforce the use of work profiles, you can whitelist applications that access corporate data and block installation of apps from unknown sources. You now have complete control over which apps have access to your corporate data.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgD91uQ5p_cUr7-CJbB9El14IMgTIN2oaAYVCuP1Dp_46O_kV7a-_La-XGFRaDrLBsWApfag7rYNUXtP5OQcvn7mqv3-2KretBaE_Trj8_vcYruylusUzzCczPlMrv39KzJjzw8XqW3O-g/s640/android-settings.png)

These steps can help you improve your organization’s security posture and become more resistant to phishing attacks. Learn more at

[gsuite.google.com/security](https://gsuite.google.com/security/?utm_source=gsuite_updates&utm_medium=blog&utm_campaign=seven_ways_secure_account)or sign up for our

[security webinar](https://cloudonair.withgoogle.com/events/exec-security-na?utm_source=gcblog&utm_medium=blog&utm_campaign=2017-17q3-gc-cc-secure-googlecloud-unpaidsocial-google-leadgen-securefuture_blog)on September 20, 2017 which features new security research from Forrester and a demonstration on how the cloud can help effectively combat cyber threats.

[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
