# Pre-launch admin controls to manage room controls on Google Meet hardware devices from Companion mode (turning on by default starting in January 2027)

Source: https://workspaceupdates.googleblog.com/2026/12/pre-launch-admin-controls-to-manage-room-controls-on-Google-Meet-hardware-devices-from-Companion-mode.html

Soon, meeting participants who join a Google Meet call in [Companion mode](https://support.google.com/meet/answer/11295507?hl=en&sjid=2491583261025231437-NA) on their personal laptop will be able to control the conference room's Google Meet hardware directly from their laptop. Once a participant is checked-in to the conference room via [Automatic room check-in](https://support.google.com/a/answer/16469989) or Connect room, they can mute or unmute the room microphone, turn the room camera on or off, adjust camera framing, raise the room's hand, and manage room audio and video settings without needing to reach the tabletop touch controller or remote.

To give administrators advance time to review and configure their fleet before this feature rolls out to end users in January 2027, we are launching the Remote room control administrator setting in the Google Admin console starting today.

| ![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjzxZdHIdLPOgN0jIMZ_u0x_KuiGZ6klMYHVY51zSOvQQudZGo96Gx_41L3gLZ-EyDIjfUbSbDoVzxQrQk0lPvp277j7peyL3i_kwT-hZaQ4xlvWzaKSrL26KXDyuBCxPIgGGHRODOLYhsU3dJ_PoqC_oJTI1jDGcxUQxSyHpwmuBKNb9KaSXab5Ix3tHI/s1600/Pre-launch%20admin%20controls%20to%20manage%20room%20controls%20on%20Google%20Meet%20hardware%20devices%20from%20Companion%20mode%20(turning%20on%20by%20default%20starting%20in%20January%202027)%20-%207147.gif>) | 
| *Room controls interface in Companion Mode - Coming soon!*   | 

**Remote room control** is **ON by default** on all supported ChromeOS and Android Google Meet hardware devices. Administrators have until **January 11, 2027** to review their fleet settings and turn the setting off on any devices where they do not want Companion mode room controls enabled before the end-user rollout begins.

In larger conference rooms or meetings where the touch controller is out of reach, in-room participants often struggle to mute/unmute the room, adjust camera framing, or change room volume. Bringing room hardware controls directly into Google Meet Companion mode on participants' personal laptops makes hybrid meetings more accessible and effortless. Physical room check-in verification ensures that only participants physically inside the conference room can control the room's hardware.

- **Prerequisites for remote room control:**
- For a Companion mode participant to see and use room controls, the room device must have **Remote room control** turned **ON**, and the participant must be checked into the room via either **Automatic room check-in** (ultrasound proximity detection) or **Connect room** (short-code pairing).
- If both **Automatic room check-in** and **Connect room** are turned off on a device, the **Remote room control** setting in the Admin console will display a reminder banner with quick links to enable either check-in method.
- **Supported and unsupported hardware:**
- Supported on all ChromeOS and Android Google Meet hardware devices, except Stargate (Not supported).
- **Fleet-wide visibility and bulk CSV updates:**
- Administrators can view, filter (Enabled / Disabled), and sort by the new **Remote room control** column in the Admin console **Devices** table.
- Administrators can also export and bulk-update the setting across their entire fleet via CSV using the **remoteRoomControl** column (on / off).

### Getting started

- **Admins:** This feature will be **ON** by default on all supported ChromeOS and Android Google Meet hardware devices and can be configured per device or in bulk via CSV:
- **Single device:** In the Admin console, go to **Menu → Devices → Google Meet hardware → Devices**, select a device, open **Device settings → Remote room control**, and turn the setting **On** or **Off**.
- **Bulk configuration:** In the Admin console **Devices** list, use the **Remote room control** filter or click **Download devices (CSV)** to update the remoteRoomControl column (on or off) across multiple devices and re-upload the CSV before **January 11, 2027.**

- **End users:** There is no end user setting for this feature. Starting **January 11, 2027**, when you join a meeting in Companion mode on your laptop and check into a Google Meet hardware room that has Remote room control enabled, room audio, video, and camera controls will automatically appear in your Google Meet call controls bar.

### Rollout pace

- **Admin Console controls, bulk CSV, and Devices list banner:**
- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available starting **December 3, 2026**
- **End-user Companion mode room controls:**
- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting **January 11, 2027**

### Availability

- Available to all Google Workspace customers with Google Meet hardware devices.

### Resources

- Google Workspace Admin Help: [Manage Google Meet hardware](https://knowledge.workspace.google.com/admin/meet-hardware/manage-google-meet-hardware)
- Google Workspace Admin Help: [Manage automatic room check-in for Google Meet hardware](https://support.google.com/a/answer/16469989)
- Google Meet Help: [Use Companion mode for hybrid learning and collaboration](https://support.google.com/meet/answer/11295507?hl=en&sjid=2491583261025231437-NA)
