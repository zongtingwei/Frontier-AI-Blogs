# Improving space creation in Google Chat

Source: https://workspaceupdates.googleblog.com/2024/01/improving-space-creation-in-google-chat.html

### What’s changing

We are making two improvements to the space creation flow in Google Chat: preventing duplicate space names and providing a method to configure spaces for specific use cases.

In order to prevent duplicate space names in Google Chat, you will no longer be able to create a space within your company’s domain if the space name already exists. Similar to the experience in Gmail and Google Groups, if a space name already exists, an error message will appear. The same will happen if a user tries to edit the name of a space to another name that already exists.

This feature will not immediately apply to space names created via Chat API. Starting **June 3, 2024,** spaces created via Chat API will also be subject to this error.

![prevent duplicate space names](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiB941odlyB1_cRfhgKJpC1JND3PpOIx5na4yz2l1ATNNikTfx39rISXz2rmHKeZwrVOj6qxgrMsubvM-dmFMAztTM5pmcoz1v83D-6HPXCI_mbJzdCzNEW6Y7r9WUrPkao9j7jt6akp6PW-MBdzl2RddBK83h_aENx7HR6cMBxHAXy4ezVmO_gA0FNuLY/s16000/prevent-dup-space-name.png)

Starting this week, you will also notice an updated user interface when creating a new space in Chat. In addition to easily determining access settings, you can now designate the space for **Collaboration** (useful for discussing a topic or team project) or for [**Announcements**](https://workspaceupdates.googleblog.com/2023/04/announcements-in-google-chat.html) (helpful for facilitating one-way controlled communication such as company-wide updates).

![new space creation flow](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgR8LRsXFGNBta51YewEkOf2HmyrO4FGejx63W8jvaTtU4XNy6YDXRHaQUoLybnss7bMEAEkM68DeVTS7LBqTCPNI48s2TmRo-xmHQbgbU6DQ7X21VEFcoU0mHKfpak2kvBUUpmInrP3cFUb8-3eLRb0JRlHiFza32o9sSiDCBZ3qGN5c2oHra9LgO02wc/s16000/type-of-space.png)

After creating the space, an updated welcome  page will appear with contextual options that provide users with next steps depending on the space type selected. For a Collaboration space, users get the options to add members, share files, assign tasks and create a welcome message that appears when a new member joins the space. You will also have the ability to toggle “History on” and will see contextual suggestions for eligible apps (based on popular apps in your domain) to explore in Marketplace and add into the space. For an Announcement space, users will get the option to add groups, manage space permissions and add guidelines on how to use the space.

![space welcome page](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi_KPUrb57U6KYa1YPwkISUnjjZhJ3s2Io3FfjK4gU6CC_PYsvW0Hv2lH2i3I_qcAUblM_HYV4SAbsuOH55Ti0l1wgPBAlm1PggfWOJbAg3Ik3xagjY_0Bfb21R_NFeFRwyv_LseJ8j0saWv9BfCCmms34u4WFKev2egcqcda1MF1VzMuRdId9QI3eLbp8/s16000/welcome-page.png)

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users:**
- You will receive an error message when editing or [creating a space](https://support.google.com/a/users/answer/9300611?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Ccreate-a-space) in Google Chat that has the name of a space that already exists. Existing spaces with the same name will not be impacted.
- Visit the Help Center to learn more about [the new space creation flow](https://support.google.com/chat/answer/7659784#space-types).
- **Developers:** Update apps created via Chat API to ensure they do not conflict with this new error code for duplicate space names by June 3, 2024.

### Rollout pace

**Duplicate space name**

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on January 25, 2024

**New space creation flow**

**Web:**

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on January 25, 2024
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on February 12, 2024

**Mobile:**

- This feature will be available on mobile by the end of Q1 2024

### Availability

- Available to all Google Workspace customers and Google Workspace Individual subscribers
