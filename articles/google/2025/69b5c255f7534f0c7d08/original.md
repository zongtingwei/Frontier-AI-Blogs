# Deploy Context-Aware Access levels in “Warn” mode

Source: https://workspaceupdates.googleblog.com/2025/08/context-aware-access-levels-warn-mode.html

### What’s changing

Admins can now select “Warn” as an action when deploying context-aware access (CAA) levels. When applied, end users will see a warning message if they do not meet their admin defined conditions for accessing [Google Workspace applications](https://support.google.com/a/answer/9275380#apps). They can click “See details” to see more information about why they received the warning – for example, they may be notified that their operating system is outdated and requires an update. The warning provides a useful reminder for the user to take action otherwise access could be blocked in the future.

It’s important to note that “Warn” mode will not block users from accessing a particular app or service and they will have the option to proceed despite the warning. “Warn” mode helps educate users if they’re trying to access apps in a less secure situation and how to remediate this risk, while reducing the workload required by admins to socialize best practices.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgbDHsPCPpMLJOqneGSkjWSQ0sKRxMIZA6kEXcOmRmynVE22MMzWfR-zvLLIsb9RI4-5boFse9QkXB9-dsL0cG-oC_6TXMNxR0kEEoSnZGcEdo-e9LSnoz0_VXm007A4n6KyYx8KnYPLNmZZTTFpoMXc1ehZaAI_dc_8ghDRr9yJNcymBYIElMcJtE5iyg/w400-h216/CAA%20warn%20mode%20user%20warning.png)

*Example of a warning notification*


*![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjjK2iPJTQThDhCS_dUr-r4zvBrUqxB9Tpes9En31SzEqhaVoH9ScBFwipdQHoNpfOJT09zZZgv9LcA2ENdL2G3ImuQvV3ArSS8tqEIomq7lO5KjKXlrPNglmhrlAhC1Poxj9szUARBjDVeIWNDGyzDY7nSeYrMW5QF94ABOwbqrAzMLJkHSSxGKacuqSg/s16000/CAA%20warn%20mode%20user%20see%20more%20message.png)*

*Example of what a user might see when they click “See details”*

### Additional details

- Warning messages will be shown to users once every 48 hours if their device and session continues to not meet access levels to ensure minimizing end user friction.
- "Access Warning Sent” and “Access Warning Viewed by User” events can [be reviewed in the CAA audit logs](https://support.google.com/a/answer/9394107) and in the [security investigation tool](https://support.google.com/a/answer/7575955) for select Google Workspace customers.

### Getting started

- **Admins:** 
- “Warn mode” can be assigned to existing CAA levels and new access levels in the Admin console. CAA levels can be applied at the OU and Group levels. Visit the Help Center to learn more about [assigning Context-Aware access levels to apps](https://support.google.com/a/answer/9261439?hl=en&ref_topic=9262521).
- You can also manage end user remediation messages to [help users to unblock apps with remediation messages in Context Aware Access](https://support.google.com/a/answer/11560430?hl=en&ref_topic=9262521&sjid=7193259797914036285-NC&authuser=0).
- **End users:** Depending on your admin configuration, you may see warning messages when trying to access apps under certain conditions.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEieBOS1IDse4Sg3Kky1EPWRYKS_n2YuHfKno3x0jroYLYUE4VoZK5zUO6t3TZH9AkPNvQVObeny3maItShaxvfp4Lew9l2mV6aY_4cJ7Ci3x5MwrbWJ4iT6qewX6fhJAAyK_L-TiJWF5bFipmkSeHWvG1bors8juJ2zqxKtL8_Lolk75Z7p_DBcO68NW7E/s16000/CAA%20warn%20mode%20admin%20console%20config.png)

*Admin app access level assignment flow*

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 5, 2025.

### Availability

Available for Google Workspace:

- Frontline Standard and Frontline Plus
- Enterprise Standard and Enterprise Plus
- Education Standard and Education Plus
- Enterprise Essentials Plus
- Cloud Identity Premium
