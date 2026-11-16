# Client-side encryption in Gmail is now available on mobile devices

Source: https://workspaceupdates.googleblog.com/2023/09/gmail-client-side-encryption-mobile.html

### What’s changing

We’re expanding [client-side encryption in Gmail](https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-for-gmail-generally-available.html) to Android and iOS devices, so you can read and write encrypted messages directly from your device. This allows your users to work with your most sensitive data from anywhere on their mobile devices while adhering to compliance and regulatory requirements. The Gmail mobile apps support encrypted mail natively, so users don't need to download multiple apps, or navigate to an external portal, to access their encrypted messages.

While Workspace [encrypts](https://workspace.google.com/learn-more/security/security-whitepaper/page-1.html) data at rest and in transit by using secure-by-design cryptographic libraries, client-side encryption ensures that you have sole control over encryption keys and access to your data. Client-side encryption ensures sensitive data in the email body and attachments are indecipherable to Google servers — you retain control over encryption keys and the identity service to access those keys. For more information, check out our [original announcement](https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-for-gmail-generally-available.html) and the [Workspace blog](https://workspace.google.com/blog/identity-and-security/accelerating-zero-trust-and-digital-sovereignty-ai).

### Getting started

- **Admins:** Admin will need to [enable the Android and iOS clients in the CSE admin interface](https://support.google.com/a/answer/10743588) in order for users to have access. This can be done in the Admin Console by going to *Security > Access and data control > Client-side encryption > Identity provider configuration.* 
- **End users:** To add client-side encryption to any message, click the lock icon and select additional encryption, and compose your message and add attachments as normal. Visit the Help Center to learn more about [using client-side encryption for Gmail](https://support.google.com/a?p=cse_gmail).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjkIPKlqUexv-LBuAbSDEmIyo3WiXoS9o6G8ewnGF2c3FImZnIsHsw55toBE4rjcY-02x6RBHmAsukt-ej43Rgk4BkbzZtji7iXG1iTquvltpgOdNy5w1OHDrwZTLuArsyMCyURjaBUR-Zn92Cs9VjiyBX-k_EitWszDBvrxqAmol0M0-hCU-4BA5J36Vo/s16000/GmailMobileCSE_R01_01-5MB.gif)

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers
