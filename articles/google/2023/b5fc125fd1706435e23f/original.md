# Configure Android zero-touch devices directly from the Admin console

Source: https://workspaceupdates.googleblog.com/2023/10/configure-android-zero-touch-devices-from-admin-console.html

### What’s changing

We’re integrating the Android Zero-Touch iFrame with the Admin console for a better, more seamless experience for admins. Zero-Touch devices are devices which have been purchased from Zero-Touch resellers and used in company owned mode.

Directly from the admin console, admins will be able to:

- Set Google Workspace provided configurations for zero-touch devices.
- Link Workspace accounts with zero-touch accounts, ensuring devices will always enroll under Google endpoint management. They’ll also have the ability to unlink accounts if needed. Note that one Workspace account can be linked to multiple zero-touch accounts, but a zero-touch account can be linked to only one Workspace account.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhG1TxyzS8uXwCKCyF2c6tNlCY7_RtSOpn2-N75uvdOOWuM2Kd_CdNRfzNgNhGkm-Vs1BRfbuS5Z7NNmaPGzKvxzXBSX7B_hGnly_JSDbZjw1AKUY12btq8kXTObU-7r6CP8e0wC0_JWeYy5Z95ffouwP1NsMSBMmLgdIu616HEzZPemAc4qfhIq8fgQx0/s16000/2.png)

*In the Admin console, navigate to Devices > Mobile & endpoints > Settings > Enrollment > Android Zero touch*

### 

Who’s impacted

Admins

### Why you’d use it

This update makes it easier for admins to specify a Zero touch configuration for their company owned devices directly from the Admin console. For enterprise mobility management partners (EMMs) this also minimizes the number of Google APIs and portals they need to interact with as well. Zero-touch devices will always enroll an account according to the GEM provided configuration — users cannot bypass this, even if they factory reset the device.

We strongly recommend that you continue to use the Zero-Touch customer portal if you need to:

- View a list of your zero-touch company owned devices
- Create more than one [custom configuration](https://support.google.com/a/answer/9508498?hl=en&ref_topic=13782289&sjid=7985178119749535378)
- Set or remove configurations from a device

### Getting started

**Admins:**

- Visit the Help Center to learn more about [setting up automatic zero-touch enrollment for Android](https://support.google.com/a/answer/13784172).
- Note that zero-touch devices will use CloudDPC as the managing agent – for more information, see this [Android Management API documentation](https://developers.google.com/android/management/provision-device#zero-touch_enrollment).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now.

### Availability

- Available to Google Workspace Business Plus, Enterprise Essentials, Enterprise Essentials Plus, Enterprise Standard, Enterprise Plus, Education Fundamentals, Education Standard, Teaching and Learning Upgrade, Education Plus, Frontline Starter and Frontline Standard customers.
- Available to Cloud Identity Premium customers.
