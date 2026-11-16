# Managed Android devices must upgrade to Android Device Policy during  March 2023

Source: https://workspaceupdates.googleblog.com/2023/03/google-apps-device-policy-upgrade-android-march-2023-update.html

### What’s changing

In 2019, we [announced](https://workspaceupdates.googleblog.com/2019/09/new-android-device-management-client-policy-API.html) that a new [Android management client](https://play.google.com/store/apps/details?id=com.google.android.apps.work.clouddpc), Android Device Policy, would replace the legacy [Google Apps Device Policy client](https://play.google.com/store/apps/details?id=com.google.android.apps.enterprise.dmagent). We’re now in the final stages of this upgrade.

**All devices with the Google Apps Device Policy will lose access during March 2023 if they have not already upgraded.**Existing Google Apps Device Policy app users must switch to Android Device Policy before then to continue syncing work data. Note that,

[per our last update](https://workspaceupdates.googleblog.com/2020/10/google-apps-device-policy-upgrade-android.html.html), the new user registration flow on the legacy Google Apps Device Policy will be blocked and users may see errors during the registration process as of January 2022. Admins can act directly from the alert in the Admin console to identify users who need to upgrade.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjlyKJn9t1j-Kg8u1k5igVYWodwt_NitV0pZv1PUo7z_QcyI1cXdv3Pw38zSlyT2BgahrCAQL-hKkgA7rfOAat_pX-QIHe3-3MDEa7oUcivscdBl0V1qsNXo-v8EZc4I4hxUbJwPCwhWrUXJB2S765qq-8Nz5gvUXoIp1vTaai6hHCc9Y4PZ5mIfyrX/s16000/unnamed%20(1).png>)

Visit the Help Center to learn more about [migrating to Android Device Policy](https://support.google.com/a/answer/9867692#transition&zippy=%2Chow-do-i-transition-my-organizations-android-devices-from-google-apps-device-policy-to-android-device-policy) and our [previous announcement](https://workspaceupdates.googleblog.com/2020/10/google-apps-device-policy-upgrade-android.html.html) for more information.

### Getting started

- **Admins:** Admins can find devices which may need to act in the Admin console. Visit our Help Center to [learn more about the differences between Android Device Policy and Google Apps Device Policy](https://support.google.com/a/answer/9867692). Different devices may need to take different steps to upgrade:
- **Advanced management devices:**
-  Find advanced management devices by going to *Admin console > Mobile devices* and filtering for Type: Android and Management level: Advanced.
- Determine which of these devices are [currently managed](https://support.google.com/a/answer/9867692#details) by the Google Apps Device Policy app and support the Android Device Policy app (i.e. devices with Android 6+ and support for a work profile)
- Send [these instructions](https://support.google.com/a/answer/9867692#transition) to your users to help them migrate to Android Device Policy.
- **Basic management devices:**
- Find basic management devices by going to *Admin console > Mobile devices* and filtering for Type: Android and Management level: Basic.
- Instruct users of these devices to [upgrade the Android OS to version 6.0 Marshmallow or later](https://support.google.com/android/answer/7680439).
- **End users:** Affected users can visit our Help Center to learn [how to transition devices from Google Apps Device Policy to Android Device Policy](https://support.google.com/a/answer/9867692#transition).

### Rollout pace

- Devices on the old agent will lose access during March 2023.
- Android Device Policy is available now and all users should upgrade to avoid disruption.
