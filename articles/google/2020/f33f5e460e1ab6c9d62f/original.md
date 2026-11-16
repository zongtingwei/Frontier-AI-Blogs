# Simplify management of company-owned iOS devices with new Apple Business Manager integration

Source: https://workspaceupdates.googleblog.com/2020/07/ios-device-management-google-endpoint-apple.html

### What’s changing

We’re launching an integration between Google endpoint management and [Apple Business Manager](https://www.apple.com/business/it/) (formerly the Device Enrollment Program, or DEP). This makes it possible to securely distribute and manage company-owned iOS devices from the Google Admin console.

The integration will enable G Suite Enterprise, G Suite Enterprise for Education, G Suite Enterprise Essentials, and Cloud Identity Premium customers to set Google endpoint management as an MDM server on Apple Business Manager.

### Who’s impacted

Admins

### Why you’d use it

With the integration between Google endpoint management and Apple Business Manager:

- Admins can manage company-owned iOS devices directly from the Admin console, in the same location as they manage other devices that access their organization’s data.
- Admins can control a wider range of features including app installation, Apple app usage, authentication methods, and more, as shown in this [table of supervised company-owned iOS device settings](https://support.google.com/a/answer/6328700#top).
- Apple Business Manager and Google endpoint management automatically sync for seamless device management.
- Users follow a simple device setup and enrollment through the built-in setup wizard.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhVOPOT4hDvBIigpR4HTxAt4ILBQa0MrJ3weBzfFiC7rN-isBXoGu6T6Ch6_ylnPa_DM12hTNvLBE6PJE19H6sAe-lF2Ka7_uetLiloPHq4oFkFW9y8_wtpyNo1hQ128QOujFrtc1wC2pg/w500-h494/iOS+DEP+google+endpoint+management.png)

*Apple Business Manager setup in the Admin console*



### Getting started

- Admins: To use this feature, you need to [enable advanced mobile management](https://support.google.com/a/answer/7396025) for iOS devices in applicable OUs, and have an Apple Business Manager account set up. Visit our Help Center to learn more about [how to set up company-owned iOS device management](http://support.google.com/a?p=setup_dep).
- End users: There is no end user setting for this feature. Once provisioned by an admin, users can follow the device setup wizard steps to enroll the device. Once the setup wizard is complete, the Google Device Policy app will automatically install and the user should sign in to it with their G Suite or Cloud Identity account.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on July 21, 2020

### Availability

- Available to G Suite Enterprise, G Suite Enterprise for Education, G Suite Enterprise Essentials, and Cloud Identity Premium customers
- Not available to G Suite Basic, G Suite Business, G Suite for Education, G Suite for Nonprofits, and G Suite Essentials customers
