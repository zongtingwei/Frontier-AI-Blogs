# Increasing flexibility when rebooting Google Meet hardware with "Reboot when idle"

Source: https://workspaceupdates.googleblog.com/2026/01/google-meet-hardware-reboot-when-idle.html

### What’s changing

We’re introducing more flexible control for administrators to reboot Google Meet hardware devices from the Admin console.

Previously, admins could only trigger an immediate reboot, which required careful timing to avoid disrupting ongoing meetings or device activity. Going forward, we are adding a “Reboot when idle” option. This feature gives admins the ability to reboot devices without worrying about interrupting users, as the system intelligently waits for the device to become inactive before initiating the restart.

The device is considered “in use” if it is:

- Connected to a Google Meet, interoperability, or livestream call.
- Presenting content via HDMI.
- Engaged in an add-on activity (e.g., a whiteboard session).

Admins will now see two options when initiating a reboot:

- **Reboot when the device becomes idle:** Queues the reboot to occur only when all user activity has ceased.
- **Reboot now, even if the device is in use:** Forces an immediate reboot, overriding current activities.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjkj5bz8IGVdqNTfbQREHswuS1HhD2aM-r515MLaQznH48LKPDBaL3b3s1xv7wrXSAwvYPEzSO7P-bOXn02XX3t0G-vuAGiRIaO1Z83C-MUO9NISjx4KDnX9vF2m3QigUwWaPi0ypnXcUj_ZxQe1nzXFZ7LQByBTL8Mstsj1mjtoE6pQ3_shYjt5vC3Jk0/s1600/Increasing%20flexibility%20when%20rebooting%20Google%20Meet%20hardware%20with%20Reboot%20when%20idle%20-%206708.png) | 
| Admins can now choose to wait for device inactivity before rebooting. | 

### Getting started

- **Admins:** Visit the Help Center to learn more about [remotely managing Meet hardware devices](https://support.google.com/a/answer/6069329).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on January 20, 2026

### Availability

- Available to all Google Workspace customers with Google Meet hardware devices

### Resources

- Google Workspace Admin Help: [Remotely manage Meet hardware devices](https://support.google.com/a/answer/6069329)
