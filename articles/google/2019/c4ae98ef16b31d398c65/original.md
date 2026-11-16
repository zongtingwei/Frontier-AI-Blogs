# Get extra visibility and control over how Drive File Stream is used in your organization

Source: https://workspaceupdates.googleblog.com/2019/04/control-drive-file-stream-wipe-cache.html

Update (December 5, 2019): The option to restrict the use of Drive File Stream to company-owned devices is now available.

[See this post for more details](https://gsuiteupdates.googleblog.com/2019/12/dfs-company-owned-devices-only.html).

Update (July 10, 2019): We’re still working on the feature that allows you to restrict use of Drive File Stream to company-owned devices only. We’ll update this post when that feature becomes available. We apologize for the delay!


*This announcement was made at[Google Cloud Next ‘19](https://cloud.withgoogle.com/next/sf) in San Francisco. Check out [Next OnAir](https://cloud.withgoogle.com/next/sf/next-onair) to tune into the livestream or watch session recordings following the event.*

### What’s changing

We’re giving admins more control over their corporate data by integrating controls for
[Drive File Stream](https://support.google.com/a/answer/7491144)into Google’s device management interface. Drive File Stream streams data between devices and the cloud to ensure users can access the files they need safely and efficiently whether they’re online or offline. Device management helps you easily manage and protect corporate data on devices.

This integration will allow admins to:

- Control which devices can use Drive File Stream by restricting use to company-owned devices only.
- See the status of Drive File Stream on a device (size of the offline content cache, software version, time of last sync etc.).
- Remotely block the device and wipe the account specific offline content cache from a machine should it become lost or they no longer want Drive File Stream to be used on the device.

### Who’s impacted

Admins only
### Why you’d use it

Drive File Stream is a simple and efficient way for users to access Drive data on Windows and Mac devices. This integration provides tools for administrators to gain extra visibility into how it’s used in their organization, and ensure corporate data is protected by controlling which devices can be used to access Drive File Stream. With the ability to block or wipe drive cache with a few clicks, admins have more control on over remediation activities.
### How to get started

- **Admins:** 
- To see the Drive File Stream information for specific devices in the Admin console at *Admin console > Device Management > Devices*.
- To restrict Drive File Stream to company owned devices, go to *Admin console > Apps > G Suite > Drive and Docs > Features and Applications > Drive File Stream > Only allow Drive File Stream on authorized devices*.
- To manually approve new Drive File Stream installations, go to *Admin console > Device management > Setup > Device Approvals > Requires Admin approval* 
- **End users:** No action needed. Notifications are sent to the user when a device is blocked, account is wiped, or if a device is pending approval.

### Additional details

**Control which devices can use Drive File Stream**

If you do not choose to manually approve devices before they can use Drive File Stream (see above), there will be no change to how your users set up Drive File Stream today unless the device also has a pending admin approval for Endpoint Verification. However, you will still be able to block and wipe Drive File Stream data from the devices. If you activate the “Requires Admin approval” setting, devices with Drive File Stream already installed will be grandfathered to continue working, unless the device also has a

[pending admin approval for endpoint verification](https://gsuiteupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html).

**See the status of Drive File Stream on devices**

With the new integration, you can see and manage the Drive File Stream information for specific devices in the Admin console at Admin console > Device Management > Devices. You’ll be able to see information such as the Drive File Stream offline content cache size, when Drive File Stream last synced, the device model, OS and more.

**Remotely block the device and wipe the Drive File Stream data**

If a device is lost or you don’t want Drive File Stream to be used on a device, you can block the device. If you do this, all Drive File Stream data will be wiped, and the device will not be able to re-login and access Drive File Stream again.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhLgXfl1xmKeoF3DRiPyIsxlPhNOLhb7Poubq4pRTqxpQw6Tj1r0kGduiJaLcYdUmZ5f_jMoucml9cqzZweGDnGq4nMIA64vW1nY7UHlTvghyphenhyphenV40n9vZ1ftyzsbTKW68YjQyV5wIAhvM5E/s640/Drive+FIle+Stream+admin+console+controls.png)

*You can see and manage Drive File Stream information in the Devices section of the Admin console.*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7kyKUrAxK3WwS972v98v5FqN6IP4Kyeja2vP9kim0DHlOJ-b1QeEn82xBYHKfTPG1JiHTEV6BaxaposI8CkZjdMd3JGrdAW69EF8Ap7a3Z7mVxQCW75ZYpCfgJZd9a8mpj9mR2HHEr3E/s400/G+Suite+Admin+Policies+for+Drive+File+Stream.png)

*New admin policies to control the use of Drive File Stream*

### Helpful links

- [G Suite Updates blog: Control access to corporate data on Chrome, Mac, and Windows devices with endpoint verification](https://gsuiteupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html) 
- [Help Center: Deploy Endpoint Verification](https://support.google.com/a/answer/7491144)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially more than 15 days for feature visibility) starting on April 10, 2019.
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially more than 15 days for feature visibility) starting on April 10, 2019.

**G Suite editions**

- Available to all G Suite editions.

**On/off by default?**

- By default, devices will be able to use Drive File Stream without specific approval. You can require manual approval by adjusting the endpoint verification setting as described [here](https://gsuiteupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html).
- Devices already using Drive File Stream will be grandfathered to continue working with Drive File Stream, unless the device also has a pending [admin approval for Endpoint Verification](https://gsuiteupdates.googleblog.com/2019/02/endpoint-verification-corporate-data.html).
- The setting to only allow Drive File Stream on company-owned devices will be OFF by default.

**Stay up to date with G Suite launches**
