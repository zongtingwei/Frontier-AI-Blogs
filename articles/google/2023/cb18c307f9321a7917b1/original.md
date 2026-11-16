# Client-side encryption for Google Calendar is now generally available

Source: https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-google-calendar.html

### What’s changing

Last year, we expanded the [client-side encryption beta to Google Calendar](http://workspaceupdates.googleblog.com/2022/10/client-side-encryption-beta-google-calendar.html) to help customers strengthen the confidentiality of their data while helping address a broad range of data sovereignty and compliance requirements. Today, we’re happy to announce that client-side encryption for Google Calendar is now generally available to eligible Workspace editions. Additionally, based on feedback from beta, we’ve extended client-side encryption to support [Key Migration](https://workspaceupdates.googleblog.com/2022/11/add-or-migrate-key-services-for-client-side-encryption.html) and [Google Takeout](https://takeout.google.com/settings/takeout).

When using client-side encryption for Calendar events, your event description, attachments, and Meet data is indecipherable to Google servers. You have control over encryption keys and the identity service to access those keys.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiS_HJWQ0OiUI0THoS1TndXBHO6_KbaatzL8tPFSDFCKSYJ41p7NxApD1WpnhUYlBLGWBUo5v_W3lc4GcOwRAUTzOZ_tUyMPeNZsjGJAyNU7PPFw6-Bo0jmSxeSjKv12WUPNwQ8dkFywfgGg1WXoYDuBZLkzsunoK61rbtj1ucI1-5JZpkIdiqY65kb/w469-h640/calendar%20cse.png)

### Who’s impacted

Admins and end users

### Why it’s important

Google Workspace already uses the latest cryptographic standards to encrypt data at rest and in transit between our facilities. With client-side encryption, we’re taking this a step further by giving customers direct control of encryption keys and the identity provider used to access those keys. This can help you strengthen the confidentiality of your data while helping to address a broad range of data sovereignty and compliance needs.

Client-side encryption allows you to create a fundamentally stronger privacy posture, whether that’s to help your organization comply with regulations like [ITAR](https://cloud.google.com/security/compliance/itar) and [CJIS](https://cloud.google.com/security/compliance/cjis) or simply to better protect the privacy of your confidential data.

### Additional details

Client-side encryption for Google Calendar on mobile is currently in beta. Google Workspace Enterprise Plus, Education Plus, and Education Standard customers are eligible to apply for the mobile beta [here](https://docs.google.com/forms/d/e/1FAIpQLSf4qxlwBm5MQmr8ga-MYUW5m5NbuT2FALoBqikuJsmNEG8UHQ/closedform?resourcekey=0-lcdhh95d3h3D67He7UXv9w) until March 3, 2023.

### Getting started

- **Admins:** This feature will be OFF by default and can be enabled at the domain, OU, and Group levels. Go to the *Admin console > Security > Access and data control > Client-side encryption*. Visit the Help Center to learn more about [client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486).
- **End users:**
- You will need to be logged in with your Identity Provider to have access to encrypted content.
- To add encryption to any event in Calendar, click on the shield icon at the top of the event creation card. This will add encryption to event description, attachments, and Meet, while other items such as event title, time, and guests remain on standard encryption.
- Visit the Help Center to learn more about [client-side encryption in Calendar](https://support.google.com/calendar/answer/12928168).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhHugnBUYiI8zD-0YElpWFcvA71oZyPYRS11TTJAAxG5vqKrPcjFRXm8cBVj73OnP7muCWytioT7bF23BVPwZbKxgL7hXCucUSnsMSYCdMh2PILfJ0QRWLXscIhl1d4CWZe_Xi3gpy-POEE4peMtqB76mvHXljAOKVjZhb4fef8G_BtQYgar1WmiHWg/s16000/Cse-calendar_animation.gif)

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollout (1–3 days for feature visibility) February 14, 2023

### Availability

- Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Education Fundamentals, Frontline, and Nonprofits, as well as legacy G Suite Basic and Business customers
- Not available to users with personal Google Accounts

### Resources

- [Google Workspace Admin Help: About client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486) 
- [Cloud Blog: Google Workspace delivers new levels of trusted collaboration for a hybrid work world](https://cloud.google.com/blog/products/workspace/new-google-workspace-security-features)
- [Cloud Blog: Introducing innovations in Google Workspace to help your organization thrive in hybrid work](https://cloud.google.com/blog/products/workspace/how-google-workspace-is-delivering-innovation-for-the-future-of-hybrid-work) 
- [Google Help: Learn about client-side encryption in Calendar](https://support.google.com/calendar/answer/12928168)
