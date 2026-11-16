# Updates to Google Workspace Public Status Dashboard and service status alerts

Source: https://workspaceupdates.googleblog.com/2021/07/google-workspace-public-status-dashboard-and-service-status-alerts-updates.html

### What’s changing

We're introducing a new Public Status Dashboard experience for Google Workspace. As part of this update, we’re enhancing the functionality of the existing [Apps outage alert system-defined rule](https://support.google.com/a/answer/139569), which provides email notifications regarding service disruptions or outages via the Public Status Dashboard. Specifically, you can now configure the rule to also deliver Apps outage alerts to the [Alert Center](https://support.google.com/a/answer/9105276), and you can retrieve the alerts using the [Alert Center API](https://developers.google.com/admin-sdk/alertcenter/reference/rest/v1beta1/AppsOutage).

### Who’s impacted

Admins

### Why it’s important

**New Public Status Dashboard Experience**

Following the [Google Maps Platform](https://cloud.google.com/blog/products/maps-platform/introducing-new-google-maps-platform-public-status-dashboard), the [Google Workspace Status Dashboard](https://www.google.com/appsstatus) will soon have a refreshed user interface, which will allow you to find and view important service status information faster. The location of the Public Status Dashboard will not change with this update, and it will continue to support RSS feed subscribers.

![The Google Workspace Status Dashboard will receive a new UI refresh, making it easier to view important information and updates.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj3QV3FZALbIgWeFuGtjoSACa1_Vq6givU0FZbP8lGV6HyzAgm245_wHKyW_rbfFFb2vDfL6yCKK6zRGqpzSos_vP1S4PwifJ1d-5xLJSmtFMymSjXZOrHfkxFSXcJb9D2Ef5MF4JPkjBs/w640-h398/1.png)

**Enhanced Apps outage alerts**

By bringing Apps outage alerts to the Alert Center, we are aligning with other Google Workspace alert types. The Apps outage alerts will share a familiar format to other alerts your organization may receive in the Alert Center.

![In addition to the Google Workspace Status Dashboard, you will be able to find Apps outage alerts in the Alert Center.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg0WRxkk_U6VpFaVWv5VuvDI2PYIBjmANmYkXqrpHzo0wOt6fXEL549BHVt3kPrGhgz8NssR1AiE3GbNPBCagzdWvAE8GBeZOrBYHY_8Ll8UISmhwitariAwlEboeLdelMLjuy2uPFipUo/w640-h248/2.png)

Additionally, we’ve updated the email notification format to contain structured information such as key issue details, the status of the affected services, and a link to the [Google Workspace Status Dashboard](https://www.google.com/appsstatus).

![We've enhanced  email notification for Apps outages to include richer information, a status of the outage, and quicklinks to more information.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWfXj_SwGcMkSYfqyOKjCTtnma9SRfUIXu9JFfdORswWzFvot8xlS0-iLcgHkYcMX7vvvDt_a2b6_btbTDsxcC70qbeWjCTXC8nA0R8_wx9GyIZQGrXKRDFcJ8wj9_4kqPuJ-cvrhTn6Q/w640-h560/3.png)

Finally, the Apps outage alerts are now available via the [Alert Center API](https://developers.google.com/admin-sdk/alertcenter/reference/alert-types) and can be identified with the ["AppsOutage" alert type](https://developers.google.com/admin-sdk/alertcenter/reference/rest/v1beta1/AppsOutage). This will allow integration with your existing alerting or ticketing systems within your organization.

**Email Notification Sender Changes**

To align with other email notifications from the Alert Center, the sender email address used for Apps outage alert email notifications is changing from **workspace-noreply@google.com** to **google-workspace-alerts-noreply@google.com**.

**The subject of these emails will not change (it will still be "Google Workspace status alert"). Any email routing or filtering based on the old sender address should be updated accordingly.**

### Getting started

- **Admins:**
- Visit the Help Center to learn more about [receiving Apps outage alerts in the Alert Center, by email, or both](https://support.google.com/a/answer/139569). Note: You will have to take action to view alerts in the Alert Center even if you have configured your settings to receive alerts via email.
- **Email Notification Sender Changes:** As noted above, please update any email routing or filtering to account for the workspace-noreply@google.com to **google-workspace-alerts-noreply@google.com** change.
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) starting on July 19, 2021.
- We anticipate the updated Google Workspace Status Dashboard to become available by July 21, 2021.

### Availability

- Available to all Google Workspace customers, as well as G Suite Basic and Business customers.
