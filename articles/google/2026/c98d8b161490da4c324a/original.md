# Google Workspace Studio support for Data Regions is now generally available

Source: https://workspaceupdates.googleblog.com/2026/11/google-workspace-studio-support-for-Data-Regions-is-now-generally-available.html

Google Workspace Studio now supports **Data Regions**, giving organizations greater governance over where their workflow data is stored at rest and processed in use. With this launch, core Workspace Studio execution and storage backends, including integrations with Gmail, Google Drive, Google Docs, Google Sheets, Google Calendar, Google Meet, and Google Chat, natively adhere to assigned United States or European Union data region policies.

In addition, a dedicated **Workspace Studio** control has been introduced within Data Regions advanced settings in the Google Admin console. This control enables administrators to determine whether users assigned to a data region can access non-regionalized steps and generative AI capabilities, or whether those features should be restricted to keep all processing strictly in-region.

Organizations with strict regulatory, data residency, or compliance requirements can now deploy Workspace Studio automations with full assurance that data at rest and in-use processing for core services remain within their designated geographic boundaries (US or EU).

**Key use cases**

- **Regulated Industry Automations:** Financial services, healthcare, and public sector organizations can automate administrative notifications and cross-app document workflows in Gmail, Drive, Docs, and Sheets while meeting strict regional data residency obligations.
- **Granular Policy Enforcement:** Administrators can apply data region policies and advanced controls to specific organizational units (OUs) or groups, enabling localized compliance without impacting global teams.
- **Audit and Compliance Readiness:** Security administrators can track and verify regional data compliance through the Security Investigation Tool (SIT).

**Considerations and limitations**

When an administrator configures the Data Regions advanced setting to turn off non-regionalized features for Workspace Studio (or Gemini in Google Workspace), steps that rely on multi-region processing will be deactivated:

- **Integrations:** Steps connecting to non-regionalized services (such as Google Tasks, Google Forms, Gemini Notebook, Webhooks, and Drive event triggers) are greyed out in the Studio builder and blocked at runtime.
- **AI Capabilities:** Generative AI features within Studio—including AI steps, natural language flow generation, and Skills—are disabled when non-regionalized processing is turned off for Workspace Studio or for Gemini in Google Workspace. Both controls must be turned on to use generative AI features in Studio.
- **Default Experience:** Users who are not covered by a Data Region policy, or whose organizational unit has non-regionalized features enabled, experience no changes to their Workspace Studio functionality.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhlJbCacVhLATFLtNfAph8vQfJdGzireHWJgzwRg3Pjh0L95JyzbW3S8pifljCwYHIu1_Fgby71Gypiimrx_LW-5EHK6GDh1n78uS5BinEOTTbfXutIHof6-uUvE-uGsC7-utx5EfYKAQDizLpOK840fnKE8g1eo4qsB7bfUKOkr5j8wyUio9Dfpjb39ko/s1600/Google%20Workspace%20Studio%20support%20for%20Data%20Regions%20is%20now%20generally%20available%20-%207372%20-%201.png) | 
| *Workspace Studio builder displaying available regionalized steps and disabled non-regionalized steps per organizational data region policy.* | 

### Getting started

- **Admins:** This feature will be **ON** by default (features that may process data across multiple regions are enabled) and can be configured at the domain, OU, or group level under **Account > Data Regions > Advanced Settings** (or **Data > Compliance > Data Regions > Advanced Settings**). Visit the Help Center to [learn more about choosing a geographic location](https://support.google.com/a/answer/14310028) for your data, [what data is covered by a data region policy](https://support.google.com/a/answer/14313033), and [advanced settings for data regions](https://knowledge.workspace.google.com/admin/compliance/set-up-advanced-settings-for-data-regions).
- **End users:** There is no end-user setting for this feature. For users under an organizational unit where non-regionalized features are disabled, unsupported steps and AI tools will display an explanatory banner indicating that they are unavailable due to administrative policy.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjJQGJWPsDuja4GQ6grH-XO6SFXJ6xpD7bBEt6hqjlf6EpGSPRs36C2MX8qZczjkNsqcaRujnvUH_ZnzmVIhmL8fzuS8wSQDwJSLA6xdh09zo2vtDrJHLVZyrRVdaCoanII19oxygSRZDIsvDHz2u9U2_lnUetHt0A7Qo1kBYLueT8kB6rf6TWRpKzRysA/s1600/Google%20Workspace%20Studio%20support%20for%20Data%20Regions%20is%20now%20generally%20available%20-%207372%20-%202.png) | 
| *Workspace Studio configuration toggle under Data regions > Advanced settings in the Admin console.* | 

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) started on November 10, 2026

### Availability

- **Business:** Business Standard and Business Plus  (provides in-region data storage only)
- **Enterprise:** Enterprise Standard (provides in-region data storage only) and Enterprise Plus (provides in-region data storage and processing)
- **Education:** Education Standard and Education Plus (provides in-region data storage only)
- **Other Editions:** Frontline Plus (provides in-region data storage and processing)
- **Add-ons:** Assured Controls, Assured Controls Plus, and Enterprise Data Regions

### Resources

- Google Workspace Admin Help: [Data covered by data regions](https://knowledge.workspace.google.com/admin/compliance/data-covered-by-data-regions#what-covered-data-services)
- Google Workspace Admin Help: [Set up advanced settings for data regions](https://knowledge.workspace.google.com/admin/compliance/set-up-advanced-settings-for-data-regions#affectedFeatures)
