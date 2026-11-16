# Simplify and strengthen sign-in by enabling passkeys for your users, available now in open beta

Source: https://workspaceupdates.googleblog.com/2023/06/passkey-open-beta.html

### What’s changing

Google Workspace is enabling the use of [passkeys](https://security.googleblog.com/2023/05/so-long-passwords-thanks-for-all-phish.html) as a simpler and safer alternative to passwords to sign-in to Google Accounts. Additionally, Workspace admins can now allow users to use passkeys to skip passwords at sign-in for Workspace apps — this feature gives users the option to skip entering their password and sign-in with passkeys using a fingerprint, face recognition, or other screen-lock mechanism across phones, laptops, or desktop.

This feature is available as an open beta, which means admins can use it without enrolling in a specific beta program.

![passkeys for your users, available now in open beta](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi0Gx2mcRB9oPcskNu2MKQ6mAOXwjY1AOAJMp4LQNBY3L66BK9T2RbvowSMbl80WYlEYxP0uivlDaWpWRswSz5gkKoAa-YreyEcAGVENIOJYff0iFwrlmR_4W6IL9PZ1qZ8AbQp239Oc1-eXE0HnJFqJYSpD1O3CNiReLGG1UXzn9_iqsVvF-NGyEA4/s16000/passkeys_1.png)

Passkeys have been designed with user privacy in mind. When a user signs in with a passkey to their Workspace apps, such as a Gmail or Google Drive, the passkey can confirm that a user has access to their device and can unlock it with a fingerprint, face recognition, or other screen-lock mechanism. The user’s biometric data is never sent to Google’s servers or other websites and apps.

### Who’s impacted

Admins and end users

### Why you’d use it

Passkeys are a new, passwordless sign-in method that can offer a more convenient and secure authentication experience across websites and apps. Passkeys are based on an [industry standard](https://fidoalliance.org/passkeys/) and available across popular browsers and operating systems that people use every day, including Android, ChromeOS, iOS, macOS, and Windows. Google early data (March - April 2023) shows that passkeys are [2x faster and 4x less error prone](https://security.googleblog.com/2023/05/making-authentication-faster-than-ever.html) than passwords.

Passkeys are based on the same public key cryptographic protocols that underpin physical security keys, such as [Titan Security Key](https://store.google.com/us/product/titan_security_key), and therefore can be resistant to phishing and other online attacks. In fact, Google research [has shown](https://security.googleblog.com/2019/05/) that security keys provide a stronger protection against automated bots, bulk phishing attacks, and targeted attacks than SMS, app-based one-time passwords, and other forms of traditional two-factor authentication (2FA). For a closer look at how passkeys work under the hood, check out our [technical blog post](https://security.googleblog.com/2023/05/so-long-passwords-thanks-for-all-phish.html).

### Getting started

- **Admins:** Admins can allow users in their organizations to skip passwords at sign-in using a passkey. By default, this setting is **off**, which means that users can’t skip passwords during sign-in, but can still create and use passkeys as a 2-Step Verification (2SV) method. To allow users to skip passwords, administrators can [follow these simple steps in the Admin console](https://support.google.com/a/answer/13529161).

![admin: passkeys for your users, available now in open beta](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdfnOCIUiyj-EmJ7jaPoQgu3bRHe8hEBD7gnkXi3ZICRs3CkD_Amvns3uy_Dj6q9phVIMhxuuHZ0EC8zXlTv5tv2YWGLswXxQIKEW1Eqq9gf8BcPGzvtq-Gb67DhXrfrgEiCBS1sF3_fGObVeqx2jv38BtVEeFJM3igQFra_yJ_XFleentC9ENVzSR/s16000/passkeys-2.png)

*Admins can turn on / off the ability to use passkeys to skip passwords in the Admin console under Security > Passwordless.*

- **End users:** If enabled by your admin, visit [g.co/passkeys](http://g.co/passkeys) to start using passkeys instead of passwords, or as a 2SV method. Visit the Help Center to learn more about [signing in with a passkey instead of a password](https://support.google.com/accounts/answer/13548313).

![passkeys for your users, available now in open beta](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiT4XZN7wkHOuqpzCLkBowbNGFSTq0EvJ0iOJq74cB_PoJuJEl_1ZvXADS1NxUJrUfQIAgDKnE1QUw0lM80BLq4nhzLusH0CmOr1kWDYWGC3Db2vporC1z_FvGIySMXvLBonlKRp4NRiANIjRh6F6YuSo79FAeDvEcVm-pZlG0Dss7tUmdV9WdJN0BC/s16000/passkeys-3.png)

*If enabled by your admin, you can opt to skip password entry in your account settings.*

### Rollout pace

- [Rapid and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility)  starting on June 5, 2023

### Availability

- Available to all Google Workspace customers and Cloud Identity customers
