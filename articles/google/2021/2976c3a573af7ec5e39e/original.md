# New option to block devices with basic management from accessing your organization’s data

Source: https://workspaceupdates.googleblog.com/2021/01/block-devices-basic-mobile-management.html

### What’s changing

We’re adding the ability for admins to manually [block or unblock](https://support.google.com/a/answer/7543044) mobile apps from accessing their organization’s Google Workspace data on Android and iOS devices with [basic mobile management](https://support.google.com/a/answer/7576736). These actions can be automated using [device management rules](https://support.google.com/a/answer/7425191) (for supported editions).

### Who’s impacted

Admins

### Why it’s important

Previously, admins had a limited set of actions they could perform with basic management—they could wipe an account or delete the device from inventory. However, they couldn’t block apps on those devices from accessing organizational data in the way that they could for devices with advanced mobile management. This launch makes that possible, helping to keep your organization’s data secure.

While the blocking action is the same for devices with basic and advanced management, advanced management allows you to proactively block devices based on the [Require Admin Approval](https://support.google.com/a/answer/7508418) setting. With basic management, you can only do this on a per-device basis.

### Getting started

- **Admins:** This feature will be available by default. To use it, navigate to a device page in the Admin console and click block device. Visit the Help Center to learn more about [blocking and unblocking devices](https://support.google.com/a/answer/7543044).
- **End users:** If a user’s device is blocked by an admin, the user will be signed out of all Google Workspace mobile apps. If they try to sign in again, they will see a message indicating that they do not have access to the app, and that they should contact their administrator for help.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZRxsaCGVvywHNt0pLM6Ymt850uM0oo-RO7X5yCl1jQDvpUvHIzXfi4QZx80yxcyw5-3s_lG1YeHlCTV4vfjcPDcILNRqpsrBXMHlevG5KYcltrGld-CgQs78I2cgAS4vEyo0qJoOihcg/w640-h208/block+device+workspace+admin.png)

*New option to block a device available for devices with basic management*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEggJ2WEwT4NU2D3ShUoU-DwB52lsZWoiAhwiz_GpGlJFpJXy0OitsKPzGj0XfZcKYxLD3UZ8AQSOz0ob9OLt3ASqKmnWDJSVMwwxH2k8yCeqkdS6_zfV656A22It6zXnd1kVCqiGf8R-Pk/w640-h234/unblock+device+workspace+admin.png)

*Once a device is manually blocked, admins can unblock the device*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhgo-JzBgeCInEDeRnHXmUXFg-egeXIiUYwSOaYjg0vDjXk7KVPm0QXSmqk0PDQbtn4a7o25_u1wEDXDkrx2qXmvguP9to29eyj7VfxdTGTGefSRwyl77T_9Rkw6wSKuPVLWz0LGb8msKs/w225-h400/device+blocked+workspace.png)

*Those trying to access Google Workspace apps on a blocked device will see a message to contact the administrator for help*


### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on January 13, 2021.

### Availability

- Available to Google Workspace Business Starter, Business Standard, Business Plus, Essentials, Enterprise Essentials, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits customers
