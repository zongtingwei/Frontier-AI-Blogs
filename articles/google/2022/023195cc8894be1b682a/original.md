# Google Workspace Client-side encryption beta expanded to include Google Calendar

Source: https://workspaceupdates.googleblog.com/2022/10/client-side-encryption-beta-google-calendar.html

*This announcement was made at [Google Cloud Next ‘22](https://cloud.withgoogle.com/next/sf). Visit the [Cloud Blog](https://cloud.google.com/blog/products/workspace/how-google-workspace-is-delivering-innovation-for-the-future-of-hybrid-work) to learn more about the latest Google Workspace innovations for the ever-changing world of work.* 

### What’s changing

[In 2021, we announced Google Workspace Client-side encryption](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features)to help customers strengthen the confidentiality of their data while helping to address a broad range of data sovereignty and compliance requirements.

Since then, we’ve made this feature available for Google Meet, Drive, Docs, Sheets, and Slides, with support for multiple file types including Office files, PDFs, and more. Today, we’re happy to announce the beta for Client-side encryption for Google Calendar. When using Client-side encryption for Calendar events, your event description, attachments, and Meet data is indecipherable to Google servers. You have control over encryption keys and the identity service to access those keys.

**Google Workspace Enterprise Plus, Education Plus, and Education Standard customers are eligible to apply for the beta[here](https://forms.gle/5o9LkuesPhzxBtzd7) until November 11, 2022.** 

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgsxx0XZKsWGWScVe8Hva4M9kHDNwmOGVCaEo5Tjp2weBrD0-dGAK63mVOX1SPiZc_hrMMh2cX1c6WrQzOOioNGSw2jKewYsvMzV_MIfE8j80-Lg8_qko6gtCv3wxd8zn2qkGZggGVfP3ieTVpAPFf1OxDjlhwr5r7dEh006Cvi10rAzaQz3SV2znNW/w472-h640/Client-side%20encryption%20for%20Calendar%20(beta).png>)

### Who’s impacted

Admins and end users

### Why it’s important

Google Workspace already uses the latest cryptographic standards to encrypt all data at rest and in transit between our facilities. With Client-side encryption, we’re taking this a step further by giving customers direct control of encryption keys and the identity provider used to access those keys. This can help you strengthen the confidentiality of your data while helping to address a broad range of data sovereignty and compliance needs.

When using Client-side encryption, your event description, attachments, and Meet data is indecipherable to Google. You can create a fundamentally stronger privacy posture, whether that’s to help your organization comply with regulations like [ITAR](https://cloud.google.com/security/compliance/itar) and [CJIS](https://cloud.google.com/security/compliance/cjis) or simply to better protect the privacy of your confidential data.

### Getting started

- **Admins:** This feature will be **OFF** by default and can be enabled at the domain, OU, and Group levels by going to the *Admin console > Security > Access and data control > Client-side encryption*. Visit the Help Center to learn more about [client side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486).
- **End users:** 
- You will need to be logged in with your Identity Provider to have access to encrypted content.
- To add encryption to any event in Calendar, click on the shield icon at the top of the event creation card. This will add encryption to event description, attachments, and Meet, while other items such as event tile, time, and guests remain on standard encryption.
- Visit the Help Center to learn more about [Calendar Client-side Encryption.](https://support.google.com/calendar/answer/12928168)![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhX6CVEvaSjpnyeEq-NVwGSr8n7xTrgQq5nr_ko3IRsQ3m_L5L2ewDyoRkVo7YdLA6sPmpUcQZmrBnxNPaknolAPgxMutR8IE9i9D6hSbk6fcm1eadAOkmY9AdKfFv1UhBUifUJUtduSuBke26bHgpeY5VBDipi4WeQR0XiM0lPiIU143BiJfXrNDN4/s16000/CSE%20Creation%20Web.gif)

### Availability

- Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Education Fundamentals, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers
- Not available to users with personal Google Accounts
