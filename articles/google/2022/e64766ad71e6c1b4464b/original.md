# New port for Google Meet media and TLS support for Meet on mobile 

Source: https://workspaceupdates.googleblog.com/2022/04/new-port-for-google-meet-media-tls-support-mobile.html

### Quick launch summary

Google Meet now supports SRTP in TLS on mobile, which increases overall compatibility and helps ensure higher quality video meetings with Google Meet.

In addition, Meet is introducing support for UDP port 3478 to deliver media (Note that existing ports 19302–19309 deliver media as well).

### Getting started

- **Admins:** If you already use Meet today, [configure your network](https://support.google.com/a/answer/1279090#whitelist) to support Meet on port 3478. **Note:** If the port is blocked, Meet will fallback to port 19302–19309. 
If you use DPI technology on port 443, add the corresponding user SNIs to the allowlist:
- **Google Workspace admins:** Meet traffic over TLS and port 3478 will use the same [fixed IP range](https://support.google.com/a/answer/1279090#whitelist&zippy=%2Cstep-allow-access-to-google-ip-address-ranges) dedicated for Google Meet in Google Workspace domains.
- **Non-Google Workspace admins:** Meet traffic over TLS and port 3478 will use the [fixed IP range](https://support.google.com/a/answer/1279090#whitelist&zippy=%2Cstep-allow-access-to-google-ip-address-ranges) dedicated for non-Google Workspace users.
- **End users:** No end-user impact.

### Rollout pace

**Meet traffic over TLS**

- This feature is available now.

**Meet traffic over port 3478:**

- [Rapid and Scheduled Release domains](https://workspaceupdates.googleblog.com/2021/06/tls-support-for-google-meet.html#:~:text=Rapid%20Release%20domains): Extended rollout (potentially longer than 15 days for feature visibility) beginning on April 26, 2022

### Availability

- Available to all Google Workspace customers, as well as legacy G Suite Basic and Business customers
