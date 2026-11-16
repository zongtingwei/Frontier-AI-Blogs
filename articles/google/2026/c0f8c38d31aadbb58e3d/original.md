# Manage Apple Intelligence Writing Tools in Google Workspace iOS apps

Source: https://workspaceupdates.googleblog.com/2026/01/manage-apple-writing-tools-workspace-ios.html

We’re launching a new administrative control to assist admins who decide to disable Apple Intelligence Writing Tools within Google Workspace apps.

With Apple's Writing Tools, part of Apple Intelligence in iOS 18.1 and later, users have options to proofread, rewrite, or summarize text. To offer additional data protection and mitigate risk on iOS devices, we are adding a dedicated setting in the Google Admin console. When this setting is turned off by an admin, the "Writing Tools" option will not appear when a user selects text within participating Google Workspace apps on their iOS device.

This feature enhances your organization's security posture by giving you granular control over how sensitive data is handled on managed iOS devices and mitigates potential conflicts with established [data loss prevention (DLP)](https://support.google.com/a/topic/7556687?hl=en&ref_topic=7558840&sjid=6320533305057951267-NC) policies.

### Additional details

- This setting applies to devices under both basic and advanced mobile management.
- Changes to this setting may take up to 24 hours to propagate, although they typically happen more quickly.
- Participating Google Workspace apps on iOS (including iPadOS) platforms include Gmail, Drive, Docs, Sheets, Slides, Meet, and Chat.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjRTjXuUwguW2SLBHUV0Lq5cCcXcSDAb76US0eHpai10pbwY9v7VZoWv3zanDVVxq14mZgurjwX-xSY4vhv1dxj-qrnTfVatZqJ56tV3L6-ev2dbKQ4U-fQSSOCjXyCmgNA10BLKnqLW7Z4g_K4d6VEk3dNi0KOmxg1A6bs_SfIgPYtVMjNitC06uM75XfR/w340-h739/image2.gif) | 
| With protection | 

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjrwgP9T06Mf62wpkFpnO5SWaA4pWYBAApV0YLo0jWi7TBGIHecV_QoaZuQLnyknxMvRnN7QyHKKAenmjf-QBgmafysrhEYDCP6ZCBbaMKS9ClWeBfBoqtTQrOXa2C7sE_s00s-lbL-mcdW7j5PFi0ESWp36BFo8w3Zv-AsV1m58_8xGVJoNZpJEWrBetHe/w342-h742/image1.gif) | 
| Without protection | 

### Getting started

- **Admins:** This new setting, called Allow Writing Tools for work data, will be on by default. You must disable it to prevent your users from accessing Apple Intelligence Writing tools. Visit the Help Center to [learn more about preventing users from using Writing Tools](https://support.google.com/a/answer/15405201?sjid=11315741843475011762-NA#writing-tools).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now

### Availability

Available for Google Workspace:

- Enterprise Standard and Plus
- Education Standard and Plus
- Frontline Standard
- Enterprise Essentials Plus

Also available for:

- Cloud Identity Premium

### Resources

- Google Workspace Admin Help: [Apply settings for iOS devices (Data sharing)](https://support.google.com/a/answer/6328700#managed_apps&zippy=%2Cdata-actions%2Capple-intelligence)
- Google Workspace Admin Help: [Prevent accidental data leaks on iOS devices (Prevent users from using Writing Tools)](https://support.google.com/a/answer/15405201?sjid=11315741843475011762-NA#writing-tools)
