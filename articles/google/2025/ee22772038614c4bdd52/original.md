# Hardware Key Certificate Management for client-side encryption in Gmail

Source: https://workspaceupdates.googleblog.com/2025/06/hardware-key-certificate-management-for-client-side-encryption-in-gmail.html

### What’s changing

Gmail now allows users with hardware keys, such as PIV/CAC smartcards, to directly manage their digital signature and encryption certificates within Gmail settings. Prior to this update, admins needed to upload encryption keys for their users – now users can configure their own keys in Gmail, without needing an admin.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjzHMfmyabVt5-HSndMJvugleczy4EOKE2_LtmvrGKFBmjVNvLtt0VCz8OtEhV0DYIn5dJQ6vgNYVlvVclPWl45TN9TKvveT_FIk_zXI1COzbtT4Gyv8YlkgG2kMDIell1k2UdjgXQ1mjU_loXUCG90JTVJlIdc4oFGRw7kiyJUIiTi1BYukHZisRam6Ak/s16000/iPvG3r7fXWnAUzT.png)

*Gmail > Settings > Accounts > Encryption certificates*

### Additional details

While Workspace [encrypts](https://workspace.google.com/learn-more/security/security-whitepaper/page-1.html) data at rest and in transit by using secure-by-design cryptographic libraries, client-side encryption ensures that you have sole control over encryption keys and access to your data. Client-side encryption ensures sensitive data in the email body and attachments are indecipherable to Google servers — you retain control over encryption keys and the identity service to access those keys. For more information, check out our [original announcement](https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-for-gmail-generally-available.html) and the [Workspace blog](https://workspace.google.com/blog/identity-and-security/accelerating-zero-trust-and-digital-sovereignty-ai).

### Getting started

- **Admins:** In order for your users to add certificates from a hardware key, you must first enable and install the Workspace Hardware Keys application to user machines.
- **End users:** Visit the Help Center to learn more about using hardware keys for encryption.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available for Google Workspace **Enterprise Plus** customers with [Assured Controls and Assured Controls Plus](https://support.google.com/a/answer/13880647)
