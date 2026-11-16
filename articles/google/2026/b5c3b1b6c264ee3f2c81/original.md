# Google Vault now supports filtered exports for Gemini in Workspace

Source: https://workspaceupdates.googleblog.com/2026/10/google-vault-now-supports-filtered-exports-for-Gemini-in-Workspace.html

Google Vault now supports eDiscovery filtered exports for Gemini in Workspace. This update adds a new data source to our AI compliance capabilities, allowing administrators to filter and export users' Gemini in Workspace conversations across apps like Gmail, Drive, Docs, Sheets, Slides and Meet in line with the security controls and privacy provisions of Vault:

- **Filter conversations by custodian and date range:** Define export scopes by specific user accounts or organizational units (OUs) up to 5,000 users in size, and filter by a specific date range (with time zone selection).
- **Export conversations in a JSON format:** Export matching conversation histories via the Vault UI or API. While exported in JSON, the metadata tags align with the GenAI conversation format used in the Gemini app.
- **Include conversation context:** Exports include user prompts, AI responses, generated attachments (such as images), and links to referenced Workspace files (such as Drive documents or Gmail threads) and citations.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg00YvebMfc_l8NywEf0t6C9cIXJjKc5jy_z_mfeu1KW2Eetzp_CYEKrCae0mP86BKDhFdfwC0Q78MQe6ZS9i5PWtrKhUfS3UOfGu7XON4gH79sGM7_vLo3QGi5jkYiH-ft7fM8qth7IvoiooWXAhmjsSDJzJjk2smt9TxzhH5YAvd_Bhj7wxZXdW1LttY/s1600/Google%20Vault%20now%20supports%20filtered%20exports%20for%20Gemini%20in%20Workspace%20-%207238.png)

Google Vault enables customers to govern and export their Google Workspace data from a central tool to meet legal and regulatory obligations. Additional information governance features for Gemini in Workspace, such as retention rules and litigation holds, will follow in future releases.

**Additional details**

- **Application scope:** This update captures Gemini in Workspace conversations created when conversation history is turned on across integrated Workspace apps (Gmail, Drive, Docs, Sheets, Slides, and Meet).
- **Conversation history settings:** Admins can use OU-level conversation history and deletion settings in the Admin console to govern data retention (such as preventing manual conversation deletion by users or configuring automatic deletion after a period of inactivity).
- **UI experience:** Admins can start an export directly from the Search tab in Vault by selecting "Gemini in Workspace" from the newly alphabetized service dropdown, entering their filter criteria, and clicking "Export."
- **API support:** Support for Vault API users will be available within 14 days of the UI rollout.

### Getting started

- **Admins:** Visit the Help Center to [learn more about using Vault to export Gemini in Workspace data](https://knowledge.workspace.google.com/vault/exports/vault-export-contents), as well as [supported services and data types](https://knowledge.workspace.google.com/vault/getting-started/supported-services-and-data-types).
- **End users:** There is no end-user setting for this feature.

### Rollout pace

- [Rapid and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- **Business:** Business Plus
- **Other Editions:** Frontline Standard and Plus; Enterprise Essentials Plus
- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Fundamentals, Standard and Plus
- **Other Add-ons:** Vault

### Resources

- Google Vault Help: [Vault export contents](https://knowledge.workspace.google.com/vault/exports/vault-export-contents)
- Google Vault Help: [Supported services & data types](https://knowledge.workspace.google.com/vault/getting-started/supported-services-and-data-types)
- Google Workspace Updates: [Gemini conversation history in Google Workspace](https://workspaceupdates.googleblog.com/2026/02/gemini-conversation-history-is-coming-to-side-panel-in-google-workspace.html)
- Google Workspace Updates: [Google Vault now supports the Gemini app](https://workspaceupdates.googleblog.com/2025/02/google-vault-now-supports-gemini.html)
- Google Workspace Updates: [Google Vault now supports retention rules and litigation holds for Gemini app](https://workspaceupdates.googleblog.com/2026/06/google-vault-now-supports-retention-rules-and-litigation-holds-for-Gemini-app.html)
