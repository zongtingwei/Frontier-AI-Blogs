# Streamline identity lifecycle management in Google Workspace with new inbound SCIM support

Source: https://workspaceupdates.googleblog.com/2026/07/streamline-identity-lifecycle-management-in-Google-Workspace-with-new-inbound-SCIM-support.html

We are excited to announce the general availability of Google Workspace inbound SCIM APIs to help IT administrators standardize identity lifecycle management. This new capability allows you to sync your Google Workspace directory in real time with any SCIM-compatible Identity Provider (IdP), HR system (HRIS), or custom application.

With inbound SCIM, when a Workspace end user’s account permissions are changed via their organization’s IdP, their access to Workspace data and any downstream apps, such as Gemini Enterprise, will also be updated in real time. Previously, customers would need to build custom integrations using Google directory APIs.

#### SCIM overview

[System for Cross-domain Identity Management (SCIM)](https://datatracker.ietf.org/doc/html/rfc7644) is an open protocol that synchronizes directory information between identity systems. With inbound SCIM, Google Workspace acts as a SCIM Service Provider, enabling compatible Identity Providers (IdPs) to automatically provision, update, and deactivate users and groups in real time.

Inbound SCIM offers:

- **Automated lifecycle management:** IT teams no longer need to manually create user accounts or update details for Workspace, saving significant time and costs.
- **Seamless onboarding and day-one productivity:** New employees have access to all Workspace productivity tools the moment they start, creating a frictionless onboarding experience.
- **Enhanced security with instant deprovisioning:** When an employee leaves your organization or changes roles, SCIM instantly pushes an update request to Workspace. This eliminates the security risks associated with orphaned accounts and makes compliance audits significantly easier.
- **Simplified admin experience:** Inbound SCIM offers a one-click token generation experience and admin controls to lock synced groups from your external source to prevent manual changes in Workspace that would conflict with your identity provider.

### Getting started

- **Admins:** This feature will be available by default and can be disabled/enabled at the domain level. Visit the Help Center to [learn more](https://knowledge.workspace.google.com/p/inbound-scim-get-started).
- **End users:** This is an admin-facing feature only.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjRZjai4_pLmCws0nWKBWlLywUvyRalsT4yyEV6_GSYqwkR5jrbfa8rpLBHLbr4re21HMpT7_XfwG6eChYUajgjut0j8H8Xl07KZt9uwfaPKBSgInml5Tnn578THOdx2Lc5NCMGfpMYV3GMNRAzOv5i8XFZiIxIikAN1Vi7kAHbxfXfMyyvVH7P7bQzRJU/s1600/Streamline%20identity%20lifecycle%20management%20in%20Google%20Workspace%20with%20new%20inbound%20SCIM%20support%20-%205487%20-%201.png) | 
| The Manage external directories page in the Admin console showing Inbound SCIM setup | 

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhp6yBrKUNP4VItoiOzn3aqXKvK5DMZUUdktjv7WK7HKWX4RdW6uyOWmSpawZWY1g1QY7OqTaAY63rffFAS-xsaOkkLntcQJSAzSw4_MBLX8tfchDslnLp5R9EKZs6_rVyBdlhsqevptpD11ampHlkkQzD8c6flzbTbxzmP8aodyCS_6eLKDgPem_6JRSo/s1600/Streamline%20identity%20lifecycle%20management%20in%20Google%20Workspace%20with%20new%20inbound%20SCIM%20support%20-%205487%20-%202.png) | 
| Configure a new Inbound SCIM connection with external IdP | 

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://knowledge.workspace.google.com/admin/releases/choose-when-users-get-new-features?visit_id=639180233279592651-2438693000&rd=1) Gradual rollout (up to 15 days for feature visibility) starting July 9, 2026

### Availability

- **Business:** Business Starter, Standard, and Plus
- **Enterprise:** Enterprise Starter, Standard, and Plus

### Resources

- Google Workspace Admin Help: [Get started with Inbound SCIM](https://knowledge.workspace.google.com/p/inbound-scim-get-started)
