# Managed Android devices must upgrade to Android Device Policy by March 19, 2022

Source: https://workspaceupdates.googleblog.com/2020/10/google-apps-device-policy-upgrade-android.html.html

**\[Updates\]**

**March 7, 2023:**All devices with the Google Apps Device Policy will lose access during March 2023. Existing Google Apps Device Policy app users must switch to Android Device Policy before then to continue syncing work data. Note that,

[per our last update](https://workspaceupdates.googleblog.com/2020/10/google-apps-device-policy-upgrade-android.html.html), the new user registration flow on Google Apps Device Policy will be blocked and users may see errors during the registration process as of January 2022. See below for more information and instructions.


**January 26, 2022:**The new user registration flow on Google Apps Device Policy will be blocked and users may see errors during the registration process.

**October 21, 2021:**We have adjusted the timing for this change. Now, Google Apps Device Policy app won't be available for new enrollments beginning January 19, 2022. Existing Google Apps Device Policy app users must switch to Android Device Policy before March 19, 2022 to continue syncing work data. Previously, we stated that users must switch before October 26, 2021.

### What’s changing

Last year, [we announced](https://gsuiteupdates.googleblog.com/2019/09/new-android-device-management-client-policy-API.html) that a new Android management client, [Android Device Policy](https://play.google.com/store/apps/details?id=com.google.android.apps.work.clouddpc), would replace the legacy [Google Apps Device Policy](https://play.google.com/store/apps/details?id=com.google.android.apps.enterprise.dmagent) client. We’re now discontinuing the legacy client.

To ensure that devices enrolled by users with [advanced management](https://support.google.com/a/answer/7396025?&ref_topic=1734198) will continue to sync and have access to data, ***users in your organization must switch to Android Device Policy before March 19, 2022***. Google Apps Device Policy app won't be available for new enrollments beginning January 19, 2022. If users still have Google Device Policy on this date, they won't be able to sync their devices or access data.

To [switch to Android Device Policy](https://support.google.com/a/answer/9867692#transition), users must have an Android 6.0 Marshmallow or later device that supports a work profile. For users with devices that don’t meet these requirements, consider [switching to basic mobile device management](https://support.google.com/a/answer/7400753?&ref_topic=1734198).

Devices enrolled by users with basic management must move to Android 6.0 Marshmallow or later before March 19, 2022 to continue enforcing a screen lock. If a user's device can't be upgraded to Android 6.0 or later, their device will continue to sync and retain access to data, however it will not be able to enforce a screen lock.

### Who’s impacted

Admins and end users

### Why it’s important

The latest Android devices and operating system (OS) versions provide [improved security features](https://source.android.com/security/enhancements). Moving to Android 6.0 (Marshmallow) or newer can help ensure all devices are protected by the latest security features, and can take advantage of improvements in the [Android enterprise experience](https://developer.android.com/work/versions).

### Getting started

- **Admins:** Admins can find devices which may need to take action in the Admin console. Visit our Help Center to [learn more about the differences between Android Device Policy and Google Apps Device Policy](https://support.google.com/a/answer/9867692). Different devices may need to take different steps to upgrade:
- Advanced management devices:
- Find advanced management devices by going to *Admin console > Mobile devices* and filtering for Type: Android and Management level: Advanced.
- Determine which of these devices are [currently managed by the Google Apps Device Policy](https://support.google.com/a/answer/9867692#details) app and support the Android Device Policy app (i.e. devices with Android 6+ and support for a work profile)
- Send [these instructions](https://support.google.com/a/answer/9867692#transition) to your users to help them migrate to Android Device Policy.
- Basic management devices:
- Find basic management devices by going to *Admin console > Mobile devices* and filtering for Type: Android and Management level: Basic.
- Instruct users of these devices to [upgrade the Android OS](https://support.google.com/android/answer/7680439) to version 6.0 Marshmallow or later.
- **End users:** Affected users can visit our Help Center to learn [how to transition devices from Google Apps Device Policy to Android Device Policy](https://support.google.com/a/answer/9867692#transition).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): All devices must complete the upgrade by March 19, 2022. Google Apps Device Policy app won't be available for new enrollments beginning January 19, 2022. Android Device Policy is available now for all users.

### Availability

- Available to Workspace Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits customers
- Not available to Workspace Essentials
