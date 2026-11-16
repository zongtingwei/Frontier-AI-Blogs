# Introducing comprehensive audit logs for Gemini Notebook in the Workspace Admin console

Source: https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html

Google Workspace administrators can now access comprehensive audit logs for Gemini Notebook in the Admin console, providing greater insights into how the application is used across their organizations. This update introduces full visibility into Gemini Notebook actions, allowing administrators to review usage and audit data access in the [security investigation tool](https://knowledge.workspace.google.com/admin/reports/gemini-notebook-log-events#sit) and [audit and investigation tool](https://knowledge.workspace.google.com/admin/reports/gemini-notebook-log-events#a-i).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiOVtPmVrWkxfPYUlCEjfAgD1_YpeR-UD-N4KJLtfDgrxoEdsW5wStz0PeI8VRNxubUXUSpD_-RBln9VbEeJZITU94WOpstIEAiYQvQqezUdHuL4ug8VSWCZr30nbdj91WTKXS8KmRHthk1yFA_VYbfqbk5xbnUm97-tUemxJwkQTF3ZIr2ScXARls89i8/s1600/Introducing%20comprehensive%20audit%20logs%20for%20Gemini%20Notebook%20in%20the%20Workspace%20Admin%20console%20-%207020.png) | 
| Gemini Notebook log events in the ‘Audit and Investigation’ tool in the Admin console. | 

#### Additional details

Administrators can track a wide range of user actions across multiple categories, including notebook visibility, user identity, IP address, and resource context. These audit logs can be exported and reviewed using BigQuery or accessed directly within the Admin console using the security investigation tool. These monitoring capabilities help administrators meet regulatory compliance requirements, understand collaboration patterns, and protect company data within their digital environments.

**Note:** While audit log storage itself follows standard Workspace regional routing policies, Gemini Notebook user data—such as notebooks, sources, and chat histories—is stored globally and does not currently support data regionalization.

### Getting started

- **Admins:** Gemini Notebook audit logs will be available by default in the Workspace Admin console, but exporting audit logs to BigQuery will be disabled until turned on. Visit the Help Center to learn more about [Gemini Notebook log events](https://knowledge.workspace.google.com/admin/reports/gemini-notebook-log-events), [schema in BigQuery](https://knowledge.workspace.google.com/admin/reports/schema-for-gemini-notebook-logs-in-bigquery) and [setting up service log exports to BigQuery](https://knowledge.workspace.google.com/admin/reports/set-up-service-log-exports-to-bigquery).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) started on September 3, 2026

### Availability

- Available to all Google Workspace customers that have access to the [security investigation tool](https://knowledge.workspace.google.com/admin/reports/gemini-notebook-log-events#sit) and [audit and investigation tool](https://knowledge.workspace.google.com/admin/reports/gemini-notebook-log-events#a-i)

### Resources

- Google Workspace Admin Help: [Gemini Notebook log events](https://knowledge.workspace.google.com/admin/reports/gemini-notebook-log-events)
