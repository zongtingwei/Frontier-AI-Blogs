# Configure and bind multiple Android Enterprise Mobility Management providers

Source: https://workspaceupdates.googleblog.com/2023/10/bind-multiple-android-enterprise-mobility-management-providers.html

### What’s changing

You can now bind multiple Android enterprise mobility management providers (EMM) to your Google Workspace account. Previously, you could only bind a single EMM within your organization. This update gives you more control over how devices in your organization are managed. Specifically, it offers:

**More flexibility:**You can choose the right EMM for each user group in your organization. For example, you can use one EMM for engineers and another for retail staff.

**Enhanced control:**You can now have multiple instances of the same EMM provider, for example a cloud instance and an on-premise instance, to manage different sets of users.

**Easier migrations:**You can now run multiple EMMs in parallel, allowing them to perform phased migrations from an old EMM to the new EMM over time.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgjtmjk7tTn7pG0X6LNVS2DoKOphHw_gULcihmrjTgQl9IQqpL27vCYgK5tITW-ish9amwZJiKozfP4hGHGeN5Qo23Bmq657CPk-_D76ghS4mtBSzKspnDjmfrJVfpKaUiW0ikl5tEvbocLQmY5IXTsElRPcKe0i3LeaWyFpJrJGm-zODmp5JPtaCEuw4M/s16000/unnamed.gif)

### Additional details

**Private apps**

We strongly recommend that admins familiarize themselves with how binding multiple EMMs will impact availability of private apps. You can find more information in our Help Center regarding [creating web apps](https://support.google.com/work/android/answer/9147423?) and [distributing private apps](https://support.google.com/work/android/answer/9495634).

**Google Play store**

If you’re binding multiple EMMs to a Google Workspace or Google Cloud identity account, you must use your EMM iframe and not [play.google.com/work](http://play.google.com/work) to access the managed Google Play store.

### Getting started

- **Admins:** To configure EMM providers, in the Admin console navigate to *Devices > Mobile & endpoints > Settings > Third-party integrations > Manage EMM providers*. Visit the Help Center to learn more about [binding multiple EMM providers and enable it for your organizational units](https://support.google.com/work/android/answer/9415508).
- **End users:** There is no end user impact or action required.

### Rollout pace

- This feature is available now for all users.

### Availability

- Available to all Google Workspace customers.
