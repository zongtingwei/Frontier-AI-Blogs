# Expanding admin privileges for Google Meet hardware devices

Source: https://workspaceupdates.googleblog.com/2023/04/more-admin-privileges-for-google-meet-hardware.html

### What’s changing

We’re increasing the number of admin privileges for Google Meet hardware devices from three to twelve. This gives admins more ways to delegate admin roles and access as it pertains to device data and management within the Admin console.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXFsyRGIea2zEYGgmPc2Dn6aJbRLCkZHCV23En45N9eziKqMgy5crWfOOJEe0_5xiLKm4nzdpCS0f8smxIL1qyFBZxdIcDuFoB_-x4Od-Ra-5HlvVQWE25JlMYvOtl1O3-fe5SU1LfwEpiOXBlTku7Ca527mweSGoWGg78jh6-EvpzQHHv47YxNY9C/w640-h318/unnamed.png)

*Previous Google Meet hardware privileges*






*![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEithkHH6DHJiIkbmM-mq8DG1vGf3g63oDfh7CvbDam60CFSs1TOP87nfp9PxoMIvrH7-_3tqeqGqx3rT2lK7JFgZksgIhdcoIMWqlUp4VGfuVIud_3BKmovLWGWfWW5ryPNhB6Vv80NBf6dAYOn_r5kv10x_z-jTyiN77kOLfStzfEJadIYD56Bn0mo/w390-h640/unnamed%20(1).png>)Updated Google Meet hardware privileges*

### Why it’s important

Previously, admins had limited ability to restrict access to Google Meet hardware data and functionality in the Admin console to their delegated admins. Aside from the [most recently added enrollment privilege](https://workspaceupdates.googleblog.com/2021/07/new-enrollment-privilege-google-meet-hardware.html), access could otherwise only be granted with or without calendar assignment functionality—no further customization was possible.

Some of the new privileges include the ability to:

- **View devices:** Admins get read-only access to device data, including issue history and fleet data export functionality; required to be able to access pages hosting functionality in many other privileges (including Manage calendar assignment, Perform actions and its child privileges, and Deprovision Google Meet hardware).
- **Manage organizational unit settings:** Admins can edit Google Meet hardware settings controlled at the organizational unit-level and move devices between organizational units
- **Manage device meetings:** Admins can connect to a meeting remotely and mute or hang up an active call

A full list of new roles, with descriptions, can be found in our [Help Center](https://support.google.com/a/answer/1219251?hl=en#Meet_hardware&zippy=%2Cgoogle-meet-hardware).

Additionally, two of the existing hardware privileges have been renamed for clarity within the new privilege structure:

- Google Meet hardware with Calendar is now **Manage Google Meet hardware and calendars.**
- Google Meet hardware without Calendar is now **Manage Google Meet hardware.**

Admins who have already been assigned existing privileges will not experience any functional changes – the privilege will remain assigned but with the updated name.

### Getting started

- **Admins**: 
Admins who wish to use this new functionality to provide more limited access will need to create a custom role ([create, edit, and delete custom admin roles](https://support.google.com/a/answer/2406043)) with the specific Google Meet hardware privileges they wish to assign to a delegated admin.  Existing admins already assigned privileges will not be affected.

### Rollout

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) beginning on April 25, 2023

### Availability

- Available for all Google Meet hardware customers.
