# Control if new Meet hardware can join calls with a new on/off setting 

Source: https://workspaceupdates.googleblog.com/2026/02/control-if-new-meet-hardware-join-calls.html

We’re introducing a “Video calling” setting for Google Meet hardware, allowing you to turn video calling on or off for a device.

**New device-level controls:**On each device's settings page in the Admin console, admins will find a new Video calling setting with an ON/OFF toggle. This lets admins enable or disable a device's ability to join meetings at any time. When a newly-enrolled device has video calling turned off, it will display the device’s serial number or name and a short URL on the screen. We've also moved Calendar into its own distinct setting.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh62CF4riKot4i5xRvUgNjT8wyxreyCxCPD59DSnMZjJUHDk3zmSz00_TWZXoLoR2FNUtVtWFJvJ-m0_Zi5zpvOZx5ksUyhKxV-z8Rb3rys75zb07P0xH8m78Mq1MXp_DiW2db9LtR0Dv9QlkQIZsj2DCoRQtKzsCa8eis_bvGqOC7JHvJzux6q4AiRlhw/s16000/6646-1.png)


*Admin console > Google Meet hardware > \[Select a device\] > Video calling and calendar*

**New default enrollment policy for secure setup:**To support large-scale or third-party installations, admins can now set a Google Meet hardware customer-level setting so all newly-enrolled devices have video calling on or off. By default, devices will continue to enroll with video calling ON.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg7ZP_YntxAQbTSWrPTl0wUFGNQ0SGwUiCC1OqXx21JN4ZA6h5_cj7w6PHJ_9Dbci5-Kb-AkkDlb08OcuCL8hgiXzA4yZhueZCVvkCWQ41Ft8xykQLgtXMVh8TZHNbMjQ3T_x4_pNjEg8YceNRPEV_ZmrzF-VpFqVzg13qgLyJmy_1INVXRl-ZbqmNGteg/s16000/6646-2.png)


*Admin console > Devices > Google Meet hardware > Settings > Service settings > New device video calling*

This feature enables a two-stage process when installers provision devices in insecure environments. First, installers with only the “Enroll Google Meet hardware” privilege enroll the device with video calling turned off. Later, admins with the “Manage devices” privilege can turn on video calling when the device is in a secure environment.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on February 11, 2026

### Availability

- All Google Workspace customers with Google Meet hardware devices

### Resources

- Google Workspace Admin Help: [Enroll devices with video calling on or off](https://support-content-draft.corp.google.com/a/answer/16589789)
- Google Workspace Admin Help: [Enroll and license Meet hardware devices](https://support-content-draft.corp.google.com/a/answer/6109380)
- Google Workspace Admin Help: [Manage Google Meet hardware](https://support-content-draft.corp.google.com/a/answer/4618201)
