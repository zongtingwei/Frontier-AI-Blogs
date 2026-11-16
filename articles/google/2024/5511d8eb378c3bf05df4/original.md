# Workspace Data Protection rules are now available for Gmail in Beta

Source: https://workspaceupdates.googleblog.com/2024/04/gmail-data-protection-rules-beta.html

### What’s changing

Launching first to beta, we’re introducing data loss prevention rules for Gmail. Data protection rules help admins and security experts build a stronger framework around sensitive data to prevent personal or proprietary information from ending up in the wrong hands. This functionality is already available in Google Chat and Google Drive, and in Gmail you’ll be able to create, implement, and investigate rules in the same manner.

Admins can create data protection rules to flag sensitive information from leaving your organization. These rules are applied to outgoing messages sent internally or externally and admins can choose whether all content (including attached files and images), the body of the email, email headers, or subject lines should be scanned. You can configure your rules to look for sensitive text strings, custom detectors, or select predefined detectors. If a message violates a rule, admins can choose to:

- **Block message** — the sender will receive a notification about message delivery failure and more information about the policy they violated.
- **Quarantine message** — the message will require review and approval by an admin before delivery. If the message is rejected by an admin, the user may receive a notification about it.
- **Audit only** — the message is delivered, but it is captured in [rule log events](https://support.google.com/a/answer/9656783?hl=en&sjid=3709309586158603357-NA) for further analysis. This is particularly advantageous because it allows admins to assess the impact of rules before introducing them to your end users.

Data loss prevention for Gmail are available for select Google Workspace customers (see the “Availability” section below) — no additional sign-up is required to use the feature.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhbadpZTjms0LwXU8WRQu7Usmv4gzHZqBDJm-a9aBDDEk7eoqwSovlGeU9HTCrYwaee2rtkCDirstA0JGSNI2xf-ThviDEfDK9liRJkBIAzliBUCMpjohDwSaXIqaCDOzpwwWki1DYWFajdth6G0dAszhWNrh0jN7SyATQ_YE1BP1dalp3WmB3d0qhALLA/s16000/3eaUtSaQF9RGgUu.png)

*Create data protection policies for Gmail alongside Drive and Chat*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgHE8g47GZzyLX5SJSYdbzEaxIhKnPy_54-e1NN-s8PoWcomrc5jfYYTtaLW1YGmf3sOticYm4o3pEspKPe5wwR8IM54qiTji7XHTjTqaG3dc-FhPGQDsyuxBBeqzFWYuvjlGQd3G5GHvMek-bDxA7HWVOM_wNmE4FQC-WaWnvTfP6PU18GAp4CVDqTT3c/s16000/9Ekqig9bYryodum.png)

*Build flexible conditions with selection of predefined and custom detectors of sensitive information*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEglNMeZK5zADBPyCPVj37fjFgBsuE_tqCRFOlGQDjjmIZKhsDpuGx9PfptPBRta8jzoT41v1aAzkndwEAnbg-950l7tjOr7CrqcoapzkZ5kJh9J3yM_I3H36obqxGLgOIot9AL3DFd6_UceGpMVwPCR-eZ_J2ge_yyYarhj84XG798GXelqPH4TDcrqDhE/s16000/gdlp3.png)

*Set up a rule with Audit Only action applied to messages sent outside of organization. The severity level for event logging is set up to ‘Medium’ and alerting via Alert Center is turned on*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg60lIGEa5ITVviY2PN8z6o7kGz3MBjLUiJArZo8h4SQvqjHi4Gr4CMijtVJySUfeU-IZ14g8bb2XLMPv3prwVbFbyzbaWBl2BnGKdsq7hrv7ejuW2KObF9UWl242r27kRDcRWpgzV4oR-UOxXhV7VS-DSI_-kor1G_7BuZWwnZ1FqASJb8xTE3YIjpuKI/s16000/gdlp4.png)

*Detailed information about the event in the Alert Center*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhpubag5YCwLaPKzgdl37lGeL_HJUKhFhGMwN0JWNSQwuUCBAAz60jr0Hnbg91spDRX2TMmeVfB6DNRizNYo7xiDwoJVZp0nteBPYlJvjTGDyFHdKXR_6P-bbkR31pIASxSL29Bxho17sVAtUPVcT4EvrGDPqrV_lXkcTG_Qje1EjQD3wMQeVC8ACpzh9k/s16000/gdlp5.png)

*Overview of DLP incidents in the Security Dashboard with further option to investigate audit logs in detail*


### Who’s impacted

Admins and end users

### Why it’s important

In addition to detecting sensitive content, DLP in Gmail offers additional benefits such as:

- **Simplified deployment and data protection policies management** with rules for Gmail, Drive and Google Chat unified into the same area and workflow.
- **Advanced detection policies** with flexible conditions, wide selection of predefined detectors for global and regional information types, custom detectors (Regular Expressions and word lists), targeting on specific parts of a message (header, subject, body).
- **Granular configuration of policies scope,** defining sender audiences (at domain, OU, and group levels) and recipient audiences (internal, external, both).
- **Actions with various levels of restriction** such as block delivery of message (Block), quarantine message for review (Quarantine), and log event for future audit (Audit only).
- **Tools for incident management and investigation** such as the Alert Center, Security Dashboard and Security Investigation Tool.

### Additional details

**How does DLP in Gmail compare to Content Compliance rules?**

Content compliance in Gmail does offer similar functionality in that you can create rules to prevent messages that contain specific content from being sent. However, unlike DLP in Gmail, admins have no way to preview the impact of these rules before deploying them broadly.

Further, content compliance offers a variety of features that are better suited for filtering content. For example, you can:

- Set up a metadata match on a range of IP addresses, and quarantine messages from IP addresses outside of the range.
- Route messages with content that matches specific text strings or patterns to a specific department, suited the best to process information.

### Getting started

- **Admins:** 
- Data loss prevention rules can be configured at the domain, OU, or group level. DLP rules can be enabled in Gmail in the Admin console under *Security > Access and data control > Data protection*. Visit the Help Center to learn more about [controlling sensitive data shared in Gmail](https://support.google.com/a/answer/14767988).
- Note that you can modify existing DLP rules for Drive and Chat to also apply to Gmail.
- DLP events can be reviewed in the [Security Investigation Tool](https://support.google.com/a/answer/7575955) or *Security > Alert Center, if alerts are configured in rules*.
- **We recommend selecting “Audit only” when you’re setting up a rule.** When selected, messages that match the conditions of a rule will be delivered with the detection being logged. This allows you to rest new rules and monitor their performance, or to passively monitor the  environment without interrupting email flow for your users.
- **Note on asynchronous and synchronous scanning:** With DLP for Gmail, data protection rules are scanned asynchronously, which means that the message is blocked or quarantined after it leaves the sender’s mailbox and before being dispatched to the recipient. We’re working on the ability to scan data protection rules synchronously when a user hits “Send” in order to notify users about sensitive content before the message leaves their mailbox.
- **Please share your feedback on this feature with us** — this will help us continue to improve the experience as we move through beta and toward general availability. You can share your feedback by selecting the “Send feedback” button located in the bottom left corner of your screen of any data protection related page in the Admin console.
- **End users:** When configured by your admins, you’ll be notified if your message contains information that violates a DLP rule

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on April 26, 2024

### Availability

Available to Google Workspace:

- **Enterprise** Standard, Enterprise Plus
- **Education** Fundamentals, Standard, Plus, and the Teaching & Learning Upgrade
- **Frontline** Standard
- **Cloud Identity** Premium customers
