# Prevent downloading, printing, or copying files by combining Data Loss Prevention rules with Context-Aware Access conditions

Source: https://workspaceupdates.googleblog.com/2024/07/combine-data-loss-prevention-rules-with-context-aware-access-conditions-for-more-file-protections.html

### What's changing

Controlling access to sensitive content stored in Google Drive is a critical component for any company's security posture. One way admins can do this is with
[data loss prevention (DLP) rules](https://support.google.com/a/answer/9656855)that enable

[Information Rights Management (IRM)](https://support.google.com/a/answer/9656855?#irmfaq)on specific files. This allows admins to disable actions that can lead to accidental or deliberate data exfiltration, such as downloading, copying, and printing.

Today, we’re expanding these protections by enabling admins to combine DLP rules with [Context-Aware Access conditions](https://support.google.com/a/answer/12645308?sjid=12873822272074096537-NC). When combined, admins can configure if IRM should be enforced based on context conditions, such as a user’s location or IP address. This gives admins the ability to configure context-aware-access conditions in a more granular way and is an important step forward in applying administrator controls at the document level. Prior to this release, Context-Aware-Access can only be used to restrict full access to an entire application.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiEr5MbaB-T8YG3ASxPNaOC7yaNQ_mx1WqHO8_5hFIzQnQajFJ5dcsXZ-L3xOccBVS_nKIaCjvQM9An39Enfley7du82mrdnN44YH7F6WWlsjBwx9rOoO7RMBzK5WEq84E9IlGEH0SkxpffiBJyphxbWjOU-Bp80nwtsdiaJErlsoCowOa5w1uVa4fLD68/s16000/unnamed.gif)

### Getting started

- **Admins:** This feature will be **OFF** by default and can be enabled per-file by creating DLP rules with a CAA access level attached. See this help center article for more information on [how to configure these rules](https://support.google.com/a/answer/13447476#zippy=%2Cexample-block-download-of-sensitive-content-on-a-device-which-is-not-admin-approved-drive-beta).
- **End users:** Depending on your admin configuration, you may be restricted from taking certain actions on Drive files.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) beginning on July 31, 2024

### Availability

Available for Google Workspace:

- **Enterprise** Standard and Plus
- **Education** Fundamentals, Standard, Plus, and the Teaching and Learning upgrade
- **Frontline** Standard
- **Essentials**: Enterprise, Enterprise Plus
