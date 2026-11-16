# The Policy API is now generally available with support for auditing more security features

Source: https://workspaceupdates.googleblog.com/2025/02/policy-api-general-availability.html

### What’s changing

We recently introduced the Policy API in [open beta](https://workspaceupdates.googleblog.com/2024/10/audit-security-settings-policy-api-open-beta.html), letting [super admins](https://support.google.com/a/answer/2405986?sjid=16687595745345361533-NC) programmatically access information regarding how their Google Workspace environment service level settings and rules are configured. Beginning today, the Policy API is now generally available with more functionality:

Admins can now use the API to audit more settings, specifically:

- Calendar
- Gmail
- Multi-factor authentication settings (2-Step Verification)

Refer to our developer documentation for a [full list of settings](https://cloud.google.com/identity/docs/concepts/supported-policy-api-settings) that can be audited by the API.

### Who’s impacted

Super admins

### Why it’s important

Simplifying the management of Workspace settings continues to be a priority for us. The Policy API is an important new tool that helps streamline the process by providing a comprehensive view of security settings as needed, eliminating the need to navigate to numerous pages in the Admin console. In forthcoming releases, the Policy API will also include the ability to configure settings.

Due to the increasing sophistication and scale of cyber threats, the Cybersecurity & Infrastructure Security Agency’s [Secure Cloud Business Applications (SCuBA)](https://www.cisa.gov/resources-tools/services/secure-cloud-business-applications-scuba-project) project provides guidance to help agencies secure their cloud business application environments. The general availability of Google’s Workspace Policy API marks a significant milestone, enabling CISA to expand [Scuba Goggles’](https://github.com/cisagov/ScubaGoggles) capabilities in assessing Google Workspace environments against CISA’s SCuBA secure configuration baselines. This advancement helps organizations better align with industry-leading security practices while maintaining operational efficiency.

ScuBA has published a new release to leverage the GWS Policy API with ScubaGoggles, an automated assessment tool that compares tenant configurations with CISA’s Google Workspace Secure Configuration Baselines.

### Getting started

- **Admins:**
- You must be a super admin to use the Policy API. Use our developer documentation to learn more about [the Policy API](https://cloud.google.com/identity/docs/reference/rest/v1/policies).
- You can also use [GAM](https://github.com/GAM-team/GAM), an open source tool for managing Workspace, which now supports the Policy API.
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available to all Google Workspace customers.
