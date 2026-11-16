# Google Workspace Client-side encryption beta expanded to include Google Meet and Google Drive for desktop

Source: https://workspaceupdates.googleblog.com/2021/11/google-workspace-client-side-encryption.html

### What’s changing

Earlier this year, we [announced the beta for Google Workspace Client-side encryption,](http://workspaceupdates.googleblog.com/2021/06/client-side-encryption-google-workspace-beta.html) specifically for [Google Drive, Docs, Sheets, and Slides,](https://cloud.google.com/blog/products/identity-security/next21-how-google-cloud-secures-the-world) with support for all file types in Drive including Office files, PDFs, and more.

We’re now expanding the beta to include desktop data for Google Meet and Google Drive.  Additionally, [key access service APIs](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features) are now publicly available for anyone to use.

*Encryption notice in Meet*

Lastly, we are adding two new Key access service partners ([Fortanix](https://resources.fortanix.com/fortanix-for-google-workspace-solution-brief), [Stormshield](https://www.stormshield.com/news/stormshield-launches-the-product-stormshield-data-security-for-google-workspace/)) for customers looking for a dedicated partner that integrates with the key access service APIs. Previously, we had announced key service partnerships with [Flowcrypt](https://flowcrypt.com/blog/article/2021-06-14-google-workspace-encryption/), [FutureX](https://www.futurex.com/news/futurex-partners-with-google-workspace), [Thales](https://cpl.thalesgroup.com/blog/data-protection/google-workspace-client-side-encryption) and [Virtru](https://www.virtru.com/google-drive-encryption/).

The beta is available to Google Workspace Enterprise Plus and Google Workspace Education Plus customers—eligible customers can now [apply for the beta here](https://docs.google.com/forms/d/e/1FAIpQLSdaaQFwmo2-RF2-AKTl7w262tbYlj5DXLyhKNYF0qOQAr5tow/viewform). **Important note:** Customers who are already participating in the beta will have to reapply for access to the Google Meet and functionality, but you will be able to reuse your key service configuration.

### Who’s impacted

Admins and developers

### Why it’s important

Google Workspace already uses the latest cryptographic standards to encrypt all data at rest and in transit between our facilities. With Client-side encryption, we’re taking this a step further by giving customers direct control of encryption keys and the identity provider used to access those keys. This can help you strengthen the confidentiality of your data while helping to address a broad range of data sovereignty and compliance needs.

When using Client-side encryption, customer data is indecipherable to Google. Customers can create a fundamentally stronger privacy posture to comply with regulations like ITAR and CJIS or simply to better protect the privacy of their confidential data

Read our announcement [post](https://cloud.google.com/blog/products/workspace/announcing-new-ways-to-build-and-integrate-applications-in-google-workspace) to [learn more about this beta and our plans for Client-side encryption across Google Workspace.](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features) 

### Additional details

If you are looking to choose a key service access partner, [Flowcrypt](https://flowcrypt.com/blog/article/2021-06-14-google-workspace-encryption/), [Fortanix](https://resources.fortanix.com/fortanix-for-google-workspace-solution-brief), [Futurex](https://www.futurex.com/news/futurex-partners-with-google-workspace), [Stormshield](https://www.stormshield.com/news/stormshield-launches-the-product-stormshield-data-security-for-google-workspace/), [Thales](https://cpl.thalesgroup.com/blog/data-protection/google-workspace-client-side-encryption), and [Virtru](https://www.virtru.com/google-drive-encryption/) have built tools in accordance with Google’s specifications and provide both key management and access control capabilities. Your partner of choice holds the key to decode encrypted Google Workspace files, and Google cannot access or decipher these files without this key.

If you prefer to build or integrate your own in-house key services, we have published the [key access service API specifications that can be used with Client-side encryption.](https://developers.google.com/workspace/cse) 

### Getting started

- **Admins:** [Use our Help Center to learn more](https://support.google.com/a?p=cse_ov) and [apply for the beta here](http://forms.gle/ZBqCoygFH4rcbnvW7).
- **Note:** If you are already participating in the beta, you will have to re-apply for access to the Google Meet functionality.
- **Developers:** [**https://developers.google.com/workspace/cse**](https://developers.google.com/workspace/cse) 
- **End users:** No end-user impact.

### Availability

- Available to Enterprise Plus and Education Plus customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Education Fundamentals, Frontline, and Nonprofits, as well as G Suite Basic and Business customers.
