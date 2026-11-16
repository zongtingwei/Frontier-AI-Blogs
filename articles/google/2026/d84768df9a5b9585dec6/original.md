# Automate workflows with custom starters and steps, third-party integrations, and webhooks in Workspace Studio

Source: https://workspaceupdates.googleblog.com/2026/09/automate-workflows-with-custom-starters-and-steps-third-party-integrations-and-webhooks-in-Workspace-Studio.html

To expand the capabilities of Workspace Studio and help teams build powerful, custom automations, we are introducing four new features for flows in Workspace Studio: custom starters, custom steps, third-party (3P) integrations, and webhooks. These new capabilities empower users to seamlessly connect custom Google Apps Script functions, integrate third-party services, and trigger external webhooks directly within flows in Workspace Studio.

All of these features are backed by granular [enterprise security controls](https://workspaceupdates.googleblog.com/2026/08/new-enterprise-security-controls-for-Workspace-Studio-enable-expanded-collaboration-use-cases.html) that allow admins to safely enable and adopt agentic capabilities across their organizations.

- **Custom starters:** Build and publish custom, real-time triggers to run flows based on events in other applications.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjgU_F1_dItQxFgbew4JjjWlqINfhfMCfx1h1ockq-0rGnNulRqddWIVCFvNDUPEJDBN5jyy3h3KKk-qs-w5mbUuuFLE8X6s_WzY2H2sFQIOvoUGl80ifEmmEMchpOaMwwdyvcDj6KdVlg9FkSDIxJRSJhllwaAMw7eYwXpHES8Uu9U4pWG7m5bpVPI5ys/s1600/Automate%20workflows%20with%20custom%20starters%20and%20steps,%20third-party%20integrations,%20and%20webhooks%20in%20Workspace%20Studio.png) | 
| Custom starter that triggers a Studio Flow from an external application | 

- **Custom steps:** Build and run custom logic (e.g. using Apps Script) and tailor flows to advanced business needs.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgkQM8Rs5TkLxQifq0WV_GMcRJJvM8YTazycczVUPaOeQfF3bAXGHwhmqVoSNXv1oLy6kjRBGA4T_-IyFRvizIOjlyP1dG9oFVL6pDOOxP6t60lWGy3kCM2Wjkzqb8CjnN0vBhMbXICH_b2hsSXTLTHaN_AiHOydiDaDLNOsyrfl4mRMWOxb6ep2zbIZkA/s1600/Automate%20workflows%20with%20custom%20starters%20and%20steps,%20third-party%20integrations,%20and%20webhooks%20in%20Workspace%20Studio%20-%206934%20-%201.png) | 
| Create custom steps using Apps Script | 

- **Third-party integrations (Beta):** Connect third-party applications and services to pass data effortlessly between Workspace and external tools to automate your business flows. The following integrations are available:
- Asana
- Confluence
- Hubspot
- Jira
- Mailchimp
- Quickbooks
- Salesforce
- Slack

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiKhmCaNP4r9fD292TVwUOFKW40cIXluQdBFUwDm7jl-om-YOKBB5-938jNAqYvnBhEy4xv71-zkXIaOFHqFuyV5plDED_37oEfgP96NFrH2k1noVemSs4ZPliYeJqSv0QlSdhr269vX13Kj_P9K6DxqPLE-csXUpK6J4qG-MZAVHBeiWYxeYNWFwowmLY/s1600/Automate%20workflows%20with%20custom%20starters%20and%20steps,%20third-party%20integrations,%20and%20webhooks%20in%20Workspace%20Studio%20-%206934%20-%202.png) | 
| Step to add a Jira comment in Studio Flows | 

- **Webhooks:** Send HTTP requests to external endpoints and trigger actions in them. On supported editions, admins can set an URL allowlist for webhook access.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg4byNpbtU4DRTglHJGlOtMNkJf7dFm2bULrET3Q1anuZHEg6hmtjzex_NlqDyuGjXJTUqeRymFsjQ0vsaj63NYteKZ2uMPYWwebhsbLK6j5zFt4lUyhVcqsHua94oV-B_Xd0qNkxu44lbS1XkN37P3Al1a_c3g0jzPBdi3DQvo1GxfNOyj5XaJ92wnFUY/s1600/Automate%20workflows%20with%20custom%20starters%20and%20steps,%20third-party%20integrations,%20and%20webhooks%20in%20Workspace%20Studio%20-%206934%20-%203.png) | 
| Webhook step in Studio Flows | 

### Getting started

- **Admins:**
- These features are OFF by default. Admins can enable them in the Workspace Admin Console under Apps > Google Workspace > Workspace Studio:
- Custom steps settings
- Integration settings
- Webhook settings
- Admins can change the human approval requirements in the Workspace Admin Console under Apps > Google Workspace > Workspace Studio > Approvals. Custom steps and Integration have their own approval settings, while Webhooks respect the approval settings for [Sensitive Steps](https://knowledge.workspace.google.com/admin/studio/require-user-approval-for-external-studio-flows).
- Visit the Admin Help Center to learn more about [setting up Workspace Studio](https://knowledge.workspace.google.com/admin/studio/get-started-workspace-studio-set-up-guide-for-admins?visit_id=639250771251039234-2511590172&rd=1), [allowing or blocking custom starters and steps](https://knowledge.workspace.google.com/admin/studio/allow-or-block-ws-custom-steps), [allowing or blocking integration steps](https://knowledge.workspace.google.com/admin/studio/allow-or-block-ws-integrations-steps), and [allowing or blocking send a webhook](https://knowledge.workspace.google.com/admin/studio/allow-or-block-send-a-webhook).
- **End users:** Try the new features in [Google Workspace Studio](https://studio.workspace.google.com/). Learn more by reviewing the Help Center articles for [Custom Starters and Steps](https://support.google.com/workspace-studio/answer/16433731?hl=en), [Third-party Integrations](https://support.google.com/workspace-studio/answer/16658279?hl=en), and [Webhooks](https://support.google.com/workspace-studio/answer/16521900?hl=en)

### Rollout pace

**Admin console settings**

- [Rapid and Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollout (1-3 days for feature visibility) starting on September 17, 2026

**End-user visible features**

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Full rollout (1-3 days for feature visibility) starting on September 21, 2026
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on September 30, 2026

### Availability

- **Business:** Business Starter, Standard, and Plus
- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Fundamentals, Standard, and Plus
- **Education Add-ons:** Google AI Pro for Education; Teaching and Learning
- **Other Add-ons:** AI Expanded Access

\*Webhook URL allowlist functionality is available for Business Plus; Enterprise Standard and Enterprise Plus; Education Standard and Education Plus

### Resources

- Google Workspace Admin Help: [Workspace Studio](https://support.google.com/a/topic/16443963)
- Workspace Studio Help: [Get Started with Workspace Studio](https://support.google.com/workspace-studio#topic=16433255)
- YouTube: [Workspace Studio Playlist](https://www.youtube.com/playlist?list=PLDdffPXqmxKNtTUF7H3mab3HEnXzxRi8V)
- Discord: [Workspace Studio Channel](https://discord.com/channels/1439825892833755370/1442898214184292402)
