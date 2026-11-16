# Scaling our Calendar Interop offering

Source: https://workspaceupdates.googleblog.com/2022/09/scaling-our-calendar-interop-offering.html

### What’s changing

Currently through [Calendar Interop](https://support.google.com/a/answer/7444958?hl=en), if a Google Calendar user wants to see the availability of a Microsoft Exchange user to schedule a meeting, the request is performed through an [Exchange role account](https://support.google.com/a/answer/7437483?hl=en&ref_topic=7438495#zippy=%2Cstep-create-an-exchange-role-account). When too many requests occur within a certain timeframe, an Exchange role account can hit its limit, and as a result the Calendar Interop service may not work as intended.

Starting this week, admins can configure multiple role accounts in the Calendar Interop Admin console. This will provide support for a higher number of requests and enable Calendar Interop to work more seamlessly at scale.

![calendar interop](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKAequ9VMNzabIZEssOqHlwVvA6oqeYlEv3IBFxM_b5joJmxBwHj1nR_RYk4clZ1HuXfgs3mqimjQ3zOh5HI8JoKIRSOlicpBv31oNWzdA71UV2ZpkJ74abhpeTkRtyVohhSpHZul4CxQSM7Hm3cuEhByDx6kK1T-YbiBpN-dxWu-AmRJdLGTZs3UU/s16000/calendar%20interop.png)

### Who’s impacted

Admins

### Why it’s important

This feature scales our [Calendar Interop](https://support.google.com/a/answer/7444958?hl=en) offering and improves the workability between Microsoft Exchange and Google Calendar.

### Getting started

- **Admins:**
- Visit the Help Center to learn more about [allowing Calendar users to see Exchange availability data](https://support.google.com/a/answer/7437483?hl=en&ref_topic=7438495#zippy=%2Cstep-set-up-the-admin-console%2Cstep-create-an-exchange-role-account).
-  If you’re using Calendar Interop with Basic authentication on Microsoft Office 365, upgrade to [OAuth 2.0](https://support.google.com/a/answer/7437483?hl=en&ref_topic=7438495#zippy=%2Cstep-oauth-for-exchange-online-only-application-set-up-in-the-microsoft-azure-portal) authentication before October 1, 2022 to retain access. [Learn more here](https://workspaceupdates.googleblog.com/2022/08/upgrade-to-oauth-2.0-to-continue-using-calendar-interop-october-1-2022.html).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) started on September 6, 2022

### Availability

- Available to all Workspace customers using Calendar Interop
