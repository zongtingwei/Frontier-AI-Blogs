# Google Meet hardware event logs are now available in the security investigation tool and BigQuery

Source: https://workspaceupdates.googleblog.com/2024/08/google-meet-hardware-logs-security-investigation-tool-big-query.html

### What’s changing

We’re pleased to announce a new set of features to help you conduct deeper analysis and more flexible issue detection within your Google Meet hardware fleet:

First, Meet hardware log events are now captured in the security investigation tool. Within the tool, you’ll be able to view historical events for your devices and create customized alerts. You can also click out to Meet hardware log events from individual device pages (*Devices > Google Meet Devices > \[Device Name\]*), allowing you to find information on specific devices even faster.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjBWMEFbaJygxDyzo48LoJX1USKh7mPMEylyP8CeBzkEyocQbenySK1fl6b8DMghLTdncH6_hNHJX_uS184YO-0Hv0dpRamEvaQBAnqLnRv7MPjPA1WsfclqzZaCHCXpMlXyHmBtC2nUsoRcf3zPQlT6zWB9G2tp37KsBQybGDrYTphs-EymfgNccBK9Mg/s16000/mh1.png)

*Meet hardware logs in the security and investigation tool*

Secondly, through integration with BigQuery, Meet hardware logs can be imported from the security investigation tool to be analyzed at scale. This is a powerful new tool that can be used to build customized views of your historical data across your entire hardware fleet. For example, you can use this data to identify which devices are the most used across your organization, which devices are experiencing the most issues within a specific timeframe, and more.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWFp4bMmDeEAdm-h2NUZ6M6GjgbB3pAWbS7ewhiD9OqYmwpWciav7lDNel3jp-2KMfXclOhEP4rR6A-aN2vM3RynTO71sCh4EAcll86U5Eis8dFTeh3HnNqIi9lJCH9-YaoiUnT3BEti2YC21YyI_gdlk4ta-ddiYrIE3rRjfDYvTn0S3D-YWH56TBiO4/s16000/mg2.png)

Specifically, you’ll be able to filter by the following details:

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjtM1yzWmpN2b7nULNOOK9hbZVRaV1ob3DCSirjhXxozUzB0cAb7K74F_7jFeY1-bgpKMZrhuJ0h2ymxV3snwQey6zkeR5uFvB7RoVhi1LGI7vzV4jSPWbj4D4HcifjZzXmxnOd94hKgIlYKr2r4e80Av2wPANypgSZxnWJpdj3i1nL2f_lOaWjkZeIHWM/s16000/mh3.png)

### Getting started

- **Admins:** These features require Google Workspace customers to have active Google Meet hardware license(s) and [proper privileges](https://support.google.com/a/answer/7532105) (*Security Center > Audit and Investigation > View > Meet Hardware*). Visit the Help Center to learn more about Meet hardware [log events in the security investigation tool](https://support.google.com/a/answer/9186729?hl=en#zippy=%2Csecurity-investigation-tool) and [reporting logs in BigQuery](https://support.google.com/a/answer/9079364).
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 12, 2024

### Availability

**The security investigation tool is available for Google Workspace:**

- **Enterprise** Standard and Plus
- **Education** Standard and Plus
- **Enterprise Essentials Plus**
- **Frontline** Standard
- **Cloud Identity** Premium

**Reporting logs in BigQuery is available for Google Workspace:**

- **Enterprise** Standard and Plus
- **Education** Standard and Plus
- **Enterprise Essentials Plus**
- **Frontline** Standard
