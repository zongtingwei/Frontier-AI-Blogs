# New enterprise security controls for Workspace Studio enable expanded collaboration use cases

Source: https://workspaceupdates.googleblog.com/2026/08/new-enterprise-security-controls-for-Workspace-Studio-enable-expanded-collaboration-use-cases.html

Workspace Studio enables users to boost their productivity with custom, no-code agentic automation. Today, we are adding a new set of enterprise security controls to enable additional collaboration use cases. These granular identity, data protection, observability, and governance controls provide admins with more confidence to safely enable and adopt agentic capabilities in their organization.

Built-in, enterprise security controls in Workspace Studio include:

- Agent identities
- Agent access management
- Agent auditing and observability
- Admin settings / human-in-the-loop (HiTL)
- Runtime protections

**Collaboration use cases**

When Studio initially launched, it was only able to assist users in their tasks, such as drafting an email, not executing tasks autonomously, such as sending an email. Now, Studio supports cross-user collaboration through the introduction of several new steps with built-in guardrails.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjD8DvRFOHPQRHJxNb8_rHQzuoX7zuvaprwvBzUf21P2O9DlTquknxIcuB2QcSpDIcWyGmEpK_WvprrselFma1K4C0rTRAIUT8eNMZW3cgRdwAIfCQmPri2axH37QvbB1-HpSWFP1tCV7cc-shOh8L8ltdRing-bbrvTtUN21rU_fXRCUZr874A5d2_hqs/w640-h565/Cross-user%20collaboration%20with%20Studio.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1zOFpemzgTqM9QeO-Rp_TNBzPxZY1pOBoT3kfrP505qwiyQoKsaHrkQmjUXJoy1-gSjOh_uiD_Qxh3ljAIhhgQxa77cITuy2VPmQvoGJacx2UxS-KDbvgV3LRUwwgkfzNZjALgbAedWcNnGVcoGxTToZv9cnYpgT_NCf6CsT0ScVxzrwkgR7VR85Inl4/s1600/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%201.png)

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiy66kimEi3ONUiKdNT8H34gsNfbMdGejIJ7rKk2YJ9slrMGuFq_PlGS9BnHQ-N-1X2WCbhQ4c_ObsKviuaM12m0sOn3s__Laq-uDd2ywwj7hhjIF2b_K6Lyf4jx3uavcq5Vni9CXH86bAnne5FynH4p_G5AmYWdVxcXy7aS5XKz7-IQPh8eDJktYZAlro/s1600/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%202.png) | 
| Collaboration actions in Studio Flows | 

**Agent identities:** Automation with flows in Studio will continue to run with the user’s identity, but in a least-privileged way. This means that the flow will have the minimal set of privileges required to run, and not the full set of privileges the owner has. When the flow executes, it will do so with a unique, auditable identifier. **Note:** the least-privilege agent identity will apply to newly created flows only.  Existing flows will be supported in the future.

**(Beta) Identity attribution:** Admins, through a new setting, will be able to decide whether the actions taken by a flow show the owner's identity, or are attributed to the flow itself, with the owner information made visible.  This will default to “on”; meaning the actions by the flow will be attributed to the flow. **Note:** the agent identity attribution setting will apply to newly created flows only.  Existing flows will be supported in the future.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEihDaxC_0Yf_NhGPsnv1yLVp8qPMdwWVtjqY2j4Niy3yNuZhu6HFQgJOAjB-dNazUMsTFnFbLu9uF3FWeVq9ld9JXSi92KUyUQdJK4Oc8UNYHNi87FKj3YzbGsjA_6FMvBxc-OBJM23MYI-VgWLVM5eraC19Qd2WmNebVH2u8SJaGUicRXU2heYfWL6FoQ/w544-h512/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%203.png) | 
| Flow represented as the owner's identity | 

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj6U5_LBW_DIIKVUZgEdVy3v4Pg8zTEu6Kf5yrIMkKus3MCYaGiXaATUOzuvVdONU5dv79Hy_V78k7mb88J4dXl03FEVqdqPPfKX_4FWgeWre5-HKjYyy1ewsDf1tbDO2YTHvNWFl4Qz9kSgNhvSDENPsnfjok7gfJPazG3Dl2FagnqebcIwpnZRvuK-Ro/w640-h314/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%204.png) | 
| Flow attributed as the flow’s name with owner’s information | 

**Auditing and observability:** Actions in Studio across configuration and execution events are recorded in Studio audit events. Additionally, audit events for actions, such as edits made to a file in Drive or emails sent in Gmail, will include flow context, such as a unique flow identifier and the owner’s information. **Note:** agent context in audit logs will apply to newly created flows only. Existing flows will be supported in the future.

**Agent access management:** In the admin console, an Agent access management dashboard gives admins the ability to suspend all flows or targeted OAuth scopes for individual flows, such as revoking Drive access. Additionally, the security investigation tool enables admins to transition directly from an audit event to the agent access management page, facilitating swift remediation during incident investigations. **Note:** after the rollout, newly created flows will be shown in Agent access management.  Existing flows will be supported in the future.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhFzTZQWOwNBtlsFqNxkGZ6E-sYiHk8TQUsIhsHr6f-C2TBrBmpStQudCsBWsJo0sZ-G3vH3lH_QfOesGLu8mAUdU3MLTHcVuK73Dqajniw7IzviVkQ342p5lUDMsX2IMocJU5KCmtfcKXJ5dYlaY2Eke1FN9QvFukiLVbIc2JTpvMFpfLNSVWfiGcJM_c/s1600/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%205.png) | 
| Agent access management dashboard | 

**Admin settings & human-in-the-loop:** Additional admin settings will support disabling specific step types for flows, disabling Gemini data access, enforcing end-user confirmation for steps that share data externally, and disabling webhook integrations.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh4_LAYzZ0v8uluohnvryFaSj47v9OnAxL6fxQPw_m29QUmmUTlzgPSATCBAHs2GSubm0KpDQPxcit_OSrE5sscAGUKZBB8tQgTVEb0l37piZ50vN1e4KOmhey5zYv1b4hlBaFJj2snSej7FTD7AGy4QwxSh0WvSAy4_l-oqvJvomhqjumwz3nF14g65J0/s1600/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%206.png) | 
| Flow asking for human approval before it sends an email externally | 

**Runtime protections:** Additional data loss prevention (DLP) features for Gemini data access and Studio flows are available for added protection. Gemini DLP restricts Gemini’s ability to access Drive data based on content conditions and labels, with support for additional services coming soon. DLP for Studio will support restrictions on Studio flow execution, including blocking or enforcing end-user review, based on conditions of the sourced data, utilized data, and data visibility of the output.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgIpPJJMVIY2iPwnDjq8yPCvXXIyQNsR6USrwf7M1mpnMJe7ztmYYuAoBoEl01vQvrdx3ziIM_fa6QHKKD4eRSklTXJq6-KDwNo4uKEx4WBu9L2tTobbuLvwQn3TV7NM5GzUKuju907kfEWBFasDYqrXINmxv7eAIJ1UsyL3ny9umMd4Cgpq4eVu370j-Q/s1600/New%20enterprise%20security%20controls%20for%20Workspace%20Studio%20enable%20expanded%20collaboration%20use%20cases%20-%206934%20-%207.png) | 
| Studio DLP | 

### Rollout pace

**Admin console settings**

- [Rapid and Scheduled Release domains:](https://support.google.com/a/answer/172177) Rollout starting today (up to 3 days for visibility)

**End-user visible features**

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Rollout starting August 20, 2026 (up to 3 days for feature visibility).
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual roll out (up to 15 days for feature visibility) starting September 1, 2026

**(Beta) Identity attribution**

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Rollout starting today, over a gradual period of 7 days
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting August 24, 2026

### Getting started

- **Admins:**
- **End users:** Once available, end users can access the steps by visiting [https://studio.workspace.google.com/](https://studio.workspace.google.com/)

### Availability

Available for Google Workspace\*:

- Business Starter, Standard, and Plus
- Enterprise Starter, Standard, and Plus
- Education Fundamentals, Standard, and Plus

Also available to\*:

- Google AI Pro for Education
- Google AI Ultra for Business

\* Gemini DLP, and DLP for Studio are available only for Frontline Standard and Frontline Plus; Enterprise Standard and Enterprise Plus; Education Fundamentals, Education Standard, and Education Plus; Enterprise Essentials Plus
