# Stronger data security and privacy with Google Workspace Client-side encryption beta

Source: https://workspaceupdates.googleblog.com/2021/06/client-side-encryption-google-workspace-beta.html

### What’s changing

Today we [announced](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features) the beta for Google Workspace Client-side encryption, which is available to Google Workspace Enterprise Plus and Google Workspace Education Plus customers. The beta will be available for Google Drive, Docs, Sheets, and Slides, with support for all file types in Drive including Office files, PDFs, and more. We’re committed to a roadmap that enables Client-side encryption across Google Workspace, including Gmail, Meet, and Calendar. Support for Google Meet is coming in the fall. Follow the [Google Workspace Updates blog](https://workspaceupdates.googleblog.com/) to learn when that’s available.

The beta will start rolling out in the next few weeks, but eligible customers can now [apply for the beta here](https://docs.google.com/forms/d/e/1FAIpQLSdaaQFwmo2-RF2-AKTl7w262tbYlj5DXLyhKNYF0qOQAr5tow/viewform).

### Who’s impacted

Admins

### Why it’s important

Google Workspace already uses the latest cryptographic standards to encrypt all data at rest and in transit between our facilities. But with Client-side encryption, we’re taking this a step further by giving customers direct control of encryption keys and the identity provider used to access those keys. This can help you strengthen the confidentiality of your data while helping to address a broad range of data sovereignty and compliance needs.

When using Client-side encryption, customer data is indecipherable to Google. Customers can create a fundamentally stronger privacy posture, whether that’s to comply with regulations like ITAR and CJIS or simply to better protect the privacy of their confidential data

Read our announcement blog post to [learn more about this beta and our plans for Client-side encryption across Google Workspace](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features).

### Additional details

To enable Client-side encryption, you’ll choose a key access service partner: [Flowcrypt](https://flowcrypt.com/blog/article/2021-06-14-google-workspace-encryption/), [Futurex](https://www.futurex.com/news/futurex-partners-with-google-workspace), [Thales](https://cpl.thalesgroup.com/blog/data-protection/google-workspace-client-side-encryption), or [Virtru](https://www.virtru.com/google-drive-encryption/). Each of these partners have built tools in accordance with Google’s specifications and provide both key management and access control capabilities. Your partner of choice holds the key to decode encrypted Google Workspace files, and Google cannot access or decipher these files without this key. If you prefer to build or integrate your own in-house key services, we will be publishing the key access service API specifications that can be used with Client-side encryption later this year.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiB8e0opQQOhEWiruHJg4jVBi1UZD2YGwy6Vi-RpwDbS6_6pAY86i7DdpppJchsBID1t3oQjNfDiWFux2gCYycpZyhac4wB5sy9Ju9jfSkODKXAiARLYe_Pg1MpgvwDQFURvG0R9hBch8I/w640-h384/client-side-encryption-in-google-drive.gif)

### Getting started

- **Admins:** [Use our Help Center to learn more](https://support.google.com/a?p=cse_ov) and [apply for the beta here](https://docs.google.com/forms/d/e/1FAIpQLSdaaQFwmo2-RF2-AKTl7w262tbYlj5DXLyhKNYF0qOQAr5tow/viewform).
- **End users:** No end-user impact.

### Rollout pace

- The beta will start rolling out in the next few weeks, but eligible customers can now [apply for the beta here](https://docs.google.com/forms/d/e/1FAIpQLSdaaQFwmo2-RF2-AKTl7w262tbYlj5DXLyhKNYF0qOQAr5tow/viewform). You’ll get more details via email a few weeks after registering your interest in the beta via the form.

### Availability

- Available to Enterprise Plus and Education Plus customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Education Fundamentals, Frontline, and Nonprofits, as well as G Suite Basic and Business customers.
