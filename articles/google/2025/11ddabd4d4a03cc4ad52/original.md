# Workspace data loss protection (DLP) for Gmail is now generally available 

Source: https://workspaceupdates.googleblog.com/2025/02/gmail-data-loss-prevention-general-availability.html

### What’s changing

A big threat organizations must prepare for is the risk of data exfiltration through unwanted and/or unauthorized means. Whether it’s small-scale, unintended sharing, or a larger breach scenario, organizations need powerful defenses to protect themselves from these risks. To that end, we’re pleased to announce that today Data Loss Prevention (DLP) is generally available in Gmail, alongside Drive and Chat.

DLP is one of the most powerful ways organizations can protect themselves from these risks. With DLP capabilities in Gmail, organizations can identify, monitor, and control the sharing of sensitive data. It works through a series of easy to apply data protection rules that can be implemented to instantly detect sensitive content in outgoing messages, including body content, attachments, headers, and subject lines.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgI82pBrE9sEnK9hVP8rLK8OpctgtzQ8zQVv7edB3vUrw4_QcqmI-uJzyEpQ24EEgBAA3OH9Sn4i0xjOmLbAOcrysbGudMnzK-x2WPDgTosqmqzRZoQpvFnBv6kNJsSMr7UbOefiGh4iy6ERGXMiUV2f7iykSBA1D9_pWEKlfNgMQFZegj8L1oeQ4CrV7E/s16000/unnamed%20(18).png>)

### 

Additional details

**How does DLP in Gmail compare to Content Compliance rules?**

[content compliance](https://support.google.com/a/answer/1346934), can still be used for different purposes, like evaluating inbound messages and routing them internally to relevant departments.

[open beta announcement](https://workspaceupdates.googleblog.com/2024/10/gmail-data-loss-prevention-enforcement-is-now-instantaneous.html).

**DLP within the Google Workspace ecosystem**

### Getting started

- **Admins:** 
- Data loss prevention rules can be configured at the domain, OU, or group level. DLP rules can be enabled in Gmail in the Admin console under *Security > Access and data control > Data protection*. Visit the Help Center to learn more about [controlling sensitive data shared in Gmail](https://support.google.com/a/answer/14767988). Note that you can modify existing DLP rules for Drive and Chat to also apply to Gmail.
- DLP events can be reviewed in the [Security Investigation Tool](https://support.google.com/a/answer/7575955) or *Security > Alert Center*, if alerts are configured in rules.
- With DLP for Gmail, data protection rules can be scanned synchronously or asynchronously. [Visit our Help Center for more information](https://support.google.com/a/answer/14767988#three).
- For new rules, we recommend starting with “Audit only” mode. This allows you to thoroughly test and monitor the rule's performance and ensure it correctly identifies the intended data without interrupting email flow for users. Once you've validated the rule's behavior and are confident in its accuracy, you can then implement actions such as blocking or warning users as needed.
- **End users:** Depending on your admin configuration, you’ll be notified if your message contains information that violates DLP rules.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on February 18, 2025

### Availability

- **Enterprise** Standard, Enterprise Plus
- **Education** Fundamentals, Standard, Plus, and the Teaching & Learning add-on
- **Frontline** Standard
- **Cloud Identity** Premium customers
