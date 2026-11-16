# Improve Google Meet livestreaming experience with more insight on eCDN performance

Source: https://workspaceupdates.googleblog.com/2024/10/google-meet-ecdn-client-debug-logs.html

### What’s changing

In July 2024, we introduced Enterprise Content Delivery Network (eCDN) support for Google Meet, which helps reduce live streaming bandwidth consumption to a fraction of the traffic volume. Today, we are announcing enhancements that will give admins greater insight to better optimize their  eCDN configuration.

eCDN is deployed according to settings and rules configured by admins to control and optimize peering across their network topology. Beginning today, admins can turn on client debug logs in the Admin console to get detailed information and better understand how configurations affect the way clients use eCDN in different parts of their private network. This information includes:

- **Device status:** information about the client's current state.
- **Network:** information about the network assigned to the client (potentially through a custom rule configuration).
- **Stats:** performance information about how the client has used the eCDN such as transfer rates and peer connections.

### Who’s impacted

Admins

### Why you’d use it

Understanding how peering rules affect the way clients use eCDN is vital for achieving bandwidth savings targets. Access to detailed information lets administrators deploy eCDN faster across their subnets while all the time being able to monitor that their rules have the intended effect. Additionally, in cases where support is needed, the information contained in the debug logs helps with troubleshooting to resolve issues faster.

### Getting started

- **Admins:** Visit the Help Center to learn more about [accessing client debug logs for eCDN performance information](https://support.google.com/a/answer/14762022?hl=en&ref_topic=14706906&sjid=4044388423326189376), as well as [turning eCDN for Meet on for your organization](https://support.google.com/a/answer/14763379).
- **End users:** There is no end user action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on October 11, 2024

### Availability

- Available to all Google Workspace customers
