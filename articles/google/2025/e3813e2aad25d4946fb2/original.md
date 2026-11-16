# Upcoming changes to reboot, alert, and log settings for Google Meet hardware devices

Source: https://workspaceupdates.googleblog.com/2025/08/meet-hardware-settings-update-reboot-alert-log-time-zone.html

### What’s changing

In the coming weeks, we will introduce changes to multiple settings in Google Meet hardware admin console that will offer new capabilities and a better experience for admins. These changes will impact the following settings:

- Alert configuration
- Time zone
- Log upload settings & Device state reporting
- Scheduled reboot

While rolling out the new changes, there will be a 2-3 week period where both the new setting and old setting will be displayed. During this time, admins will see a banner in the admin console indicating this, as well as a banner indicating your previous configuration is being migrated.

**Alert configuration:**

Alerts will be more streamlined with a separate setting for Email alerts and SMS alerts. There will be one checkbox per SMS and per email alert. Options to select alerts for missing microphone, missing default camera, and other device and peripheral issues will be displayed for both email and text message alerts.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhR_oOKLQ9sY1IyYsb-rKn5E5kMBbKja2P85f723CXLAdr2MArDxqe3fYqEx5wG2EfMbOVpMjfFjWNfWAS7ij4ayj_96WsYHpHfjTlywWhgObEfh2zrEO-UD5joo_CzgxniFhB58LUf0iDlEDwU7XeOXNj5Tl8EWbAeYGyFmNaUBtNxiMDbUi6HNeKPIJY/s16000/Alerts%20(old).png>)

*The existing Alerts experience*

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjDJi9GfXCRfDiaxZJNFdU_1d_BLktw3DPfh3W5hgguy7ehzsWaA_J_vr5QGqaUGW4NDGg5X1ghHwv-D6ufa0PqrkHHD9TsZ1_2XtCJM_a_kOcH1jwHDEbrnVoM1aGfJVA7KnUZvqWLa-gQ3bVteh4AEWhHIVX68YKx9faP-X0dou4ldZAG0XRR9t-ImZo/s16000/Alerts%20(new).png>)

*The updated, streamlined Alerts experience*

**Time zone:**

We have simplified the time zone setting so it’s more customizable. The new time zone options allow admins to use the time zone configured during setup for their devices, manually select the time zone, use the device IP address, or location to detect the time zone. Note: Devices not running on ChromeOS are not supported by this feature.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhLxKzGzhONDzqrXOu8yyhe_TaBRJpdugVbhWByN3eZBEw6TBvjKu9pVHZWjIB0tTezSAuQaoOPgHQqD6TmEYR_IvW99RZYFlwQpLQT170NfF0SOCE_NrhEJyv8FfMYdNX7-NAOOagUTD-uRTuIg7FNDiRm2CLie9DM3msAW0iZBS8SHZfPRip3LdP5JQ4/s16000/Time%20zone%20(old).png>)

*The existing Time zone experience*

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjRecWpoeRZQofgNUnCY6uUGOSzPhJyDhWJgIXZOgXI4TLlK1vbTu4XD1yMbyb3zPyszQjOfRym33r7zjwk6dqTqFgYONDaiiwBbc98EMT7d7GtwXvb0p2JlYzPJVx0P1By6qN-Ll-I8aO4YS3RZZE1dEz0ZETDLK7zM7kEBOIFhThFt07imLKsX7X6SZE/s16000/Time%20zone%20(New).png>)

*The updated, streamlined Time zone experience*

**Log Upload Settings & Device State Reporting:**

Currently, there are three separate settings in the Admin console which control whether error reports, metrics, and logs are uploaded for troubleshooting purposes:

- Report diagnostics > Send Google usage metrics and logs to improve meeting room hardware
- Logs and feedback > Send Google usage metrics and logs periodically and after each meeting for troubleshooting purposes
- Error reporting > Send error reports to Google

Going forward, this will be controlled by one unified setting found under Google Meet Hardware > Settings > Data Sharing. This update provides a more straightforward, easy to understand experience for Admins.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgQCQ9oQyAnmKU9O0R8s8NaiUDXNBJAekDtKooXSoy2A_CnnxGX4FdeidUhY9Q9-xPWlFmX03NsJn1XGCAr2uOVtmmV-fop6cr_Z0ycXfKlxrehNljxvd7SrhulcqIAWNWyq6HcDmrQVLVq8b65buMEgMMJmxFtP0r4xF7FCbDRrOHyzCgLxY8vHOEkm44/s16000/Log%20Upload%20(old).png>)

*The existing Log Upload Settings & Device State Reporting*

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgbAs-C_vIskrlNePDwIvvmCQNNkelpuudV2gtoXFeiDLmrOR08FuBfGbMlPlBtfYVoG3BQiUfc5Er1UX0PBaTOUw-DH56gYbEeZmVwFyp-gMJg4MYYZVBwLQ5CDQMgNht43DzGrAJiPDyOCdDdq84g9YCuBdvoEKUYmfwsc2KH8c57tSotkGEob2UpBlU/s16000/Log%20Upload%20(new).png>)

*The updated Log Upload Settings & Device State Reporting*

Since we’re consolidating three separate settings into one, your previous selections will determine the default ON/OFF state for the new setting:

- If you have ANY of the three original settings disabled, the new unified setting will be OFF by default.
- If you have ALL three of the original settings enabled, the new unified setting will be ON by default.

Additionally, the device state reporting will now be enabled for all Google Meet Hardware customers. Device state reporting provides essential insights for Google Meet hardware admins to actively manage GMH deployments, including device health, network connectivity to facilitate troubleshooting, proactive maintenance, and informed decision-making.

**Scheduled Reboot:**

Currently, you can set reboots to occur at a frequency (between 1-7 days). Soon, you'll be able to select specific days of the week for reboots. This change will make scheduled reboots happen more predictably.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEht9RdDBzX1RvZAYzHTEc5_u4_0ps__dxQIqnfgGxlO1nEIxYXL5sgffOAM_C6At8H87KTFf6gctLuVrMv3UQmXFFvOM3_FX6VgT49CXffs1wQxQ39LDVX582cU-142ROcf_udv0baok2MFIZm6xFnWNOdQ65kCfkNDiNAb-ZbQkuSZjaY0dwBKLg1NAOg/s16000/scheduled%20reboot%20(old).png>)

*The existing Scheduled Reboot*

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhxoqxL-QYSfIYj4cbn4urrEVOx3EB5xQdtbCvWy0bAtQ_jRLBQ23aHBifuswyEDj3Svgp7MXA8FrBQXS46Qc1OOkpjdvseMFsPEM59BV7nA9Q7bYrMHGzMRvLfDajP0xzsBNSij78cCqRQgbML3C-O2kZVsbGaW5keWEKPn_W3QGCh4rX8m5o4-o5xREM/s16000/scheduled%20reboot%20(new).png>)

*The Updated Scheduled Reboot*

We recommend that you review your settings to make sure you know when your devices will reboot. If you take no action on your reboot settings, they will be migrated as follows: 



| Reboot Frequency (Old Setting) | Day (New Setting) | 
|---|---|
| 1 | Daily | 
| 2, 3, 4, 5, 6 | Monday, Thursday | 
| 7 | Monday | 

### Additional details

[Audit logs](https://support.google.com/a/answer/4579579?product_name=UnuFlow&hl=en&visit_id=638681978420564073-2475118366&rd=1&src=supportwidget0&hl=en)for all of the new simplified settings outlined in this post can be found under “Change application setting”. Legacy settings will continue to generate audit logs under the “Chromebox for meetings Device Setting Change” event until they are removed from the user interface.

### Getting started

- **Admins:** Scheduled reboot settings are applied at the OU level and respect the date and time zones of the specific devices within those OUs. Visit the Help Center to [learn more about time zone and reboot settings for Google Meet  hardware devices](https://support.google.com/a/answer/4440079?hl=en).
Visit the Help Center to [learn more about collecting Meet hardware system logs & how to contact support](https://support.google.com/a/answer/7680067).
- **End users:** There is no end user action required.

### Rollout pace

- Rapid and Scheduled Release domains: Gradual rollout (up to 15 days for feature visibility) starting August 21, 2025

### Availability

- Available to all Google Workspace customers with Google Meet hardware devices
