# Updates for exporting Google Meet hardware fleet data and bulk device configurations

Source: https://workspaceupdates.googleblog.com/2023/10/updates-for-exporting-and-bulk-configuring-google-meet-hardware-devices.html

### What’s changing

We’re making three updates to the way admins manage their Google Meet hardware devices: 



**Filtered fleet data export**

First, when you generate an export of your device data, that export will now use all active filters you selected on the Device list page prior to initiating the download. Previously, this action ignored filters and generated data from every device in your entire fleet. 



**Bulk updates via CSV upload**

Second, you can now make bulk updates to your device settings by uploading a modified export of your device data in CSV format with your desired changes. Prior to this change, the only way to make bulk changes to device settings that are managed at the individual device level (as opposed to organizational unit level) was to select up to 50 devices at a time on the Device list page and trigger a bulk action.  This change will allow customers with large fleets to save time by cutting down on repeated, manual steps when rolling out changes to hundreds or even thousands of devices.



**Important note:**We recommend carefully

[reviewing the Help Center article](https://support.google.com/a/answer/14138985)before using this feature, as there is no automatic way to revert changes. The only way to undo changes is to use the bulk update feature again with an earlier, clean fleet data export file, so be sure to keep one saved.

Admins must have the requisite [Google Meet hardware admin privileges](https://support.google.com/a/answer/1219251?hl=en#Meet_hardware) to successfully bulk update devices (Manage devices for most changes, and Manage organizational unit settings when using it to move devices between organizational units).  This feature cannot be used to assign calendars at this time.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj0JMh4iOUQWjhTluqc3SwydrCa-MNIHPMdnpn2AUyI_BSgv7jLWHBNLJzi7m4JlsxO_-RGAcgjMJDc_ZgYNGiooHyjInezyE6AxM_7e0S9cIMMuzLuy8RHliO8rVKmagG8u8Qk49pRQ9yXrmewrdhW9eM_yChGpksj9RkOYbGpjre6_F64igmxwr5-5DQ/s16000/11.png)

**Alert silencing**

We’re also making it possible to temporarily silence device and peripheral alerts. This is helpful when rooms are temporarily taken down for maintenance. You can select a duration of time the alerts should be silenced for, and add a note regarding the silenced alerts so other Meet hardware admins can reference. You can also filter your devices by “silenced” and “unsilenced” from *Devices > Google Meet hardware > Devices.’*’

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1J5JLgf0p3qCpGhsv_u3z1-lU5CHglDMsfNONLs_kmdADCuyQQkxTPYvs29hQTqbQ-VVv0EOvfDYW5ZA5KC-5h59c_kidtftbgO9UEc7kqv0ey35GzwR7B7T_VH5M9tvNv3LeL7dtB6XdBY7YCdkCZr8O7i41tCViXHNDUTavFyjumWb_wquGYmmV_d4/s16000/1.png)

In addition, we’ve added a new customer-level setting at *Devices > Google Meet hardware > Settings > Service settings* called **New device alerts** that now allows admins to specify whether newly enrolled devices automatically have their alerts silenced or not.

### Getting started

- Admins: Visit the Help Center to learn more about how to do a [fleet data export](https://support.google.com/a/answer/4489450?hl=en#zippy=%2Cdownload-a-list-of-devices), [bulk update devices](https://support.google.com/a/answer/14138985), or [silence alerts](https://support.google.com/a/answer/9269992).
- End users: There is no end user impact or action required.

### Rollout pace

- **Filtered fleet data export:** Gradual rollout (up to 15 days for feature visibility) starting on October 12, 2023
- **Bulk updates via CSV upload:** Gradual rollout (up to 15 days for feature visibility) starting on October 12, 2023
- **Alert silencing:** Gradual rollout (up to 15 days for feature visibility) starting on November 7, 2023

### Availability

- Available to all Google Workspace customers with Google Meet hardware devices

### Resources

- [Google Workspace Admin Help: View & edit device information](https://support.google.com/a/answer/4489450)
- [Google Workspace Admin Help: Administrator privilege definitions](https://support.google.com/a/answer/1219251?hl=en#Meet_hardware)
- [Google Workspace Admin Help: Get connectivity and peripheral alerts](https://support.google.com/a/answer/9269992)
- [Google Workspace Admin Help: Make a bulk update to multiple Google Meet hardware devices by uploading a modified fleet data export file](https://support.google.com/a/answer/14138985)
