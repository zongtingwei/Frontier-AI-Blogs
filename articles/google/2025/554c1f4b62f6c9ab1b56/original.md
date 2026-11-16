# Improving Google Meet hardware admin log events with more granular information

Source: https://workspaceupdates.googleblog.com/2025/07/google-meet-hardware-admin-log-event-improvements.html

### What’s changing

We’re improving the granularity of Google Meet hardware Admin log events. This upgrade offers a more comprehensive and precise audit trail, enabling you to better track and understand administrative actions related to your Google Meet hardware. This increased visibility will enhance your organization's security and facilitate more effective troubleshooting. 



First, the “HANGOUTS DEVICE SETTING” event category is going away and will be replaced with a new event type: “GOOGLE MEET HARDWARE”.  This does not apply for “Chromebox for meetings Device Setting Change”, which will move to “APPLICATION SETTING” in a follow-up launch.

The following changes  made in the Google Meet hardware Admin console will be logged as an [Admin log event](https://support.google.com/a/answer/4579579?product_name=UnuFlow&hl=en&visit_id=638681978420564073-2475118366&rd=1&src=supportwidget0&hl=en) under “GOOGLE MEET HARDWARE”:

- Change lifecycle state on Meet device 
- Change OU membership of Meet device 
- Change properties on Meet device 
  - This includes all information found in the Admin console under *Devices > Google Meet Hardware > Devices > \[Device name\] > Device settings*.

- Perform bulk action on Meet devices
- Perform command on Meet device


![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhTaLhk0M3WriuhI42eCAXnU4aFj17Z0syd4cd7MCLZNcNKP-kfwjqYu0dFWDO8c2ACCEf0t2FHexqY6uqO3-dj3kCwz5sPFIA4Z3iDxSslchlhzoHg1oke3jcVwomKpps2tUfgNC3AvCxuCMSS9czlbnzxBnFvidTXR6iU-oh1LfR5jQSvx2DRYTuaK_8/s16000/unnamed%20(69).png>)

- Device ID
- Resource ID(s) for Serial Number
- Device type (will always be ‘meet’)
- Action(s) (if applicable)
- Setting name (if applicable)
- And, if applicable, additional information, such as the meeting code and more.

Note that some fields are not visible in the log viewer by default; you can add additional fields using the “Manage columns” button.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiaysMLt9K7JltbXbxrHEageJ0KdYXKObBOmw8EdEAM_g_77Cj-yd4GeMeMswqaL8xamEcpatgH8S7Z6yPCcTe6pO5nT7v2LzmqO5S8M8yD2r2OvLFPdLaqI_SCRpCJKnybvESH-_d_tF0mAewYuqLZUoFot6bNzTA_YeaqDxLTPqhfQd0Dsc9aTHHtlyM/s16000/unnamed%20(70).png>)

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjFl7H3lEBvYINhJuthniYRxd7AlZoReFYYidgtydCT4d37Xq-5qdmo54cYbXAOhCO3d_3vaQz_p3wKS6UpxSdplHl6y3vAAe7Jj-jtar4d-upUWPCLxdJsmCAVL0XMRXG7ro8OgbRYyfi22MGVnU-MDMHJDnMyhxp06pnyp7zJmNIfHU3MRNnj2w5O_IU/s16000/unnamed%20(71).png>)

### Additional details

In the coming months, we are removing all events under the “HANGOUTS DEVICE SETTINGS” event type since the product name is obsolete, and the new events will include this information and even more data. Prior to their removal, you’ll still be able to filter for these events, however new activity will be only captured under the new “GOOGLE MEET HARDWARE” events.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjxrRLAdv8g4DIa6WTousjGAUuTJm8tCpp71TVmiuQqbc1k0H7yS8FP6bZ5kzeEfqk9flBitY_Kaj0x67098pOY4dFBo46J08ZAr5cAGc4iWbFyKSJq_1yPYb9MtzBUm2m4j0WmBUeqi48O1iX0oMWhR4Byd0cTA-5kqiWaFus_QoVwQtvLEF06HIT-sho/s16000/unnamed%20(72).png>)

This table has more details:

### 

Getting started

- **Admins:** Visit the Help Center to learn more about [admin log events](https://support.google.com/a/answer/4579579?product_name=UnuFlow&hl=en&visit_id=638681978420564073-2475118366&rd=1&src=supportwidget0&hl=en).
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on July 7, 2025.

**Important note:**The new log events will be available in the user interface via the Event filter drop-down under “Google Meet Hardware” beginning July 7, 2025, however data will remain under the old log events (“Hangouts Device Settings”).Data will become available under the new log events starting July 21, 2025. You can use the time in between to update any scripts or rules to align with the new log events.

### 

Availability

- This update impacts all Google Workspace customers with Google Meet hardware devices.
