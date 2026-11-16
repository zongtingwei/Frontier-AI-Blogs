# Stronger data security and privacy with Google Workspace Client-side encryption, GA support for Drive, Docs, Sheets, and Slides

Source: https://workspaceupdates.googleblog.com/2022/03/stronger-data-security-and-privacy-with.html

### What’s changing

Last year [we announced](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features) the beta for Google Workspace Client-side encryption. Now, this feature is generally available for Google Drive, Docs, Sheets and Slides, with support for multiple file types including Office files, PDFs, and more.

This is a step in our commitment to enable Client-side encryption across Google Workspace, including Gmail, Meet, and Calendar. Follow the [Google Workspace Updates blog](https://workspaceupdates.googleblog.com/) to be informed on our next milestones on Client-side encryption.

### Who’s impacted

Admins

### Why it’s important

Google Workspace already uses the latest cryptographic standards to encrypt all data by default, at rest and in transit between our facilities. Client-side encryption goes beyond this,  giving you authoritative control and privacy as the sole owner of private encryption keys and the identity provider used to access those keys.

This can help you strengthen the confidentiality of your sensitive or regulated data while addressing a broad range of data sovereignty and compliance needs.

When using Client-side encryption, your data is indecipherable to Google. You can create a fundamentally stronger privacy posture, whether that’s to help your organization comply with regulations like [ITAR](https://cloud.google.com/security/compliance/itar) and [CJIS](https://cloud.google.com/security/compliance/cjis) or simply to better protect the privacy of your confidential data.

Read our announcement blog post to learn our plans for [Client-side encryption across Google Workspace](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features).

### Additional details

To enable Client-side encryption, you’ll choose a key access service partner: [Flowcrypt,](https://flowcrypt.com/blog/article/2021-06-14-google-workspace-encryption/) [Fortanix](https://fortanix.com/), [Futurex](https://www.futurex.com/news/futurex-partners-with-google-workspace), [Stormshield,](https://www.stormshield.com/) [Thales,](https://cpl.thalesgroup.com/blog/data-protection/google-workspace-client-side-encryption) or [Virtru](https://www.virtru.com/google-drive-encryption/). Each of these partners have built tools in accordance with Google’s specifications and provide both key management and access control capabilities. Your partner of choice either holds the key to decode encrypted Google Workspace files or simply provides you with software that allows you to hold the keys on-premise. Either way, Google cannot decipher these files without this key, which Google never has access to. You can also decide to build your own key service implementation using our [API specifications](https://developers.google.com/workspace/cse).

### Getting started

- **Admins:** This feature will be OFF by default and can be enabled at the domain, OU, and Group levels (*Admin console > Security > Access and data control > Client-side encryption*). Visit our Help Center to learn more about [client side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486).
- **End users:** [Get started with encrypted files in Drive, Docs, Sheets & Slides](https://support.google.com/docs/answer/10519333?p=editors_encryption) 

### Rollout pace

- [Rapid and Schedule Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on March 31, 2022

### Availability

- Available to Enterprise Plus and Education Plus customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Education Fundamentals, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers.
