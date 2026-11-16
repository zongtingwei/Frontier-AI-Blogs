# Google Meet logs will now show encryption type for call endpoints

Source: https://workspaceupdates.googleblog.com/2025/08/meet-cse-audit-log-encryption-type.html

### What's Changing

We’re adding an additional data field for Google Meet log events: encryption\_type, which will indicate whether standard cloud encryption or client-side encryption was used for a call endpoint. This information can also be called using the Admin Reports SDK API under the values: cloud\_encryption and cse\_encryption.
![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiPjKtWp-DPFO6OJ6Ww6o0u7v9FhmsLilkaP9u51RRiPKGREpGPsKivtZnuJ06gqSadh3oxczjsCYo8A7YzufSazVvEf8XkZB8eMZajakWA8G7nGeEGH4auj1HW3LjirR1IQSsGyRcIS8yxKYKserdaOQpw9qBfIGtx0D7inHixlytZm68yIca32ttmJ8Q/w640-h476/meet-cse-log-events.png)

*Example of a meeting without client-side encryption and a meeting with standard encryption. The encryption type will be captured in Meet log events going forward.*

### Rollout Pace:

Rolling out now to [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177).

### Availability:

Available in the audit and investigation tool for all Google Workspace customers and for [select Google Workspace customers in the Security Investigation tool](https://support.google.com/a/answer/7575955), as well as the [Admin Reports SDK API](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/meet).
