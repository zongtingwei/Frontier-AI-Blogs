# See encryption status and security patch level for devices with basic mobile management

Source: https://workspaceupdates.googleblog.com/2019/09/encryption-status-security-patch-basic-mobile-management.html

### What’s changing

We will now show more information about devices with
[basic mobile management](https://support.google.com/a/answer/1734200)in the G Suite Admin console. Specifically, for supported device models and manufacturers, admins will now be able to see the encryption state and the security patch level for Android devices. Previously, this information was only available for devices with

[advanced mobile management](https://support.google.com/a/answer/1734200).

### Who’s impacted

Admins only
### Why you’d use it

Encryption state and security patch level are important pieces of information for assessing device security. There is less risk of a data leak from a lost or stolen mobile device if that device is encrypted and password protected. Devices with more recent security patch levels are typically less susceptible to attacks than devices with older patch levels.
By making this information available for more devices, we hope you can better understand potential security vulnerabilities, better track the progress of security improvement initiatives, and make access-level decisions and rules to help ensure data is secure in your organization.

### How to get started

- **Admins**: See our Help Center for more information about how to [manage your organization’s mobile devices](https://support.google.com/a/answer/1734200).
- **End users**: No action needed.

### Additional details

Encryption status is available for Android devices with
[API level 11](https://developer.android.com/guide/topics/manifest/uses-sdk-element.html#ApiLevels)(Android 3.0) and up, and security patch level is available for Android devices with

[API level 23](https://developer.android.com/guide/topics/manifest/uses-sdk-element.html#ApiLevels)(Android M) and up.

- You can see both encryption status and security patch level on the device detail page for each device in the Admin console. This is available to all G Suite customers.
- You can also see the security patch level in the [devices audit logs](https://support.google.com/a/answer/6350074) at *Admin console > Reports > Devices*. Note that the devices audit log is only available to G Suite Business, G Suite Enterprise, and G Suite Enterprise for Education domains.
- You can set up rules based on this information to [automate mobile management tasks](https://support.google.com/a/answer/7425191).

*![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjuYDxrB4ZgpNIk_sfa1rTC7tADQQbPOBZJhZOZbB-6RNQkS-Zan5PnXyyFcHageN06JfpNnwCflX1csJ7zRO9Oeee_9UUmH_XOleSYtDpFNsE84DPNp55yJoVf-x9mzADGxb5jgEhFG0A/s640/encryption+status+security+patch+for+basic+devices.png)*

*See encryption status and security patch level for devices with basic mobile management* 

### Helpful links

- [Help Center: Manage your organization's mobile devices](https://support.google.com/a/answer/1734200)
- [Help Center: Compare mobile management features](https://support.google.com/a/answer/7576736)
- [Help Center: Devices audit logs](https://support.google.com/a/answer/6350074)
- [Help Center: Automate mobile management tasks with rules](https://support.google.com/a/answer/7425191)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on September 3, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on September 3, 2019

**G Suite editions**

Available to all G Suite editions

**On/off by default?**

This feature will be ON by default.

**Stay up to date with G Suite launches**
