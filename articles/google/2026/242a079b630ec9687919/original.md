# Expanded nested filtering across Google Workspace log events in the Admin console

Source: https://workspaceupdates.googleblog.com/2026/12/expanded-nested-filtering-across-google-Workspace-log-events-in-the-Admin-console.html

Earlier this year, we introduced [expanded event fields in Workspace audit logs](https://workspaceupdates.googleblog.com/2026/04/workspace-audit-logs-new-functionality-and-expanded-event-fields-in-the-admin-console.html) and [nested log filtering for Gmail and Google Drive](https://workspaceupdates.googleblog.com/2026/03/workspace-audit-logs-new-functionality.html). We are now expanding nested filtering across all applicable log event data sources in the security investigation tool and the audit and investigation tool, using both the linear filter and the condition builder.

Administrators can now filter investigations across supported data sources using four nested attribute groups:

- **Network info (new filter):** Filter by IP ASN, Region code, and Subdivision code across applicable log event data sources (such as Admin, Drive, Gmail, Chat, Chrome, Calendar, Meet, Groups, SAML, OAuth, Gemini App, Gemini for Workspace, Gemini Notebook, and Workspace Studio).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhbVGU9FqJCN643iI-5u2-Cr3spQ0FSq9r9QecdPE2UxAY8dvctSKrQvodSQhwZvnrHh6ba95OVpA0tTe8grlSO-e9xjXxaVCjsYDfzJjQ1PulICMmA1OeiYyLYuu_K8jRGN78Ac5EbOVhdqCGlq9AEMmq3xRkPsTQNrWN5T4nkqwKGibaCFYEUedWYeM4/s1600/Expanded%20nested%20filtering%20across%20Google%20Workspace%20log%20events%20in%20the%20Admin%20console%20-%207452%20-%201.png) | 

- **Resources:** Filter by Resource ID, Resource title, Resource type, and Owner details (Owner type and Owner identity) across additional log event data sources where the Resources column is available, including Admin, Assignments, Calendar, Chat, Chrome, Data Migration, Directory Sync, Gemini App, Gemini Notebook, Groups, Groups Enterprise, Keep, Looker Studio, Meet, Meet Hardware, Vault, Voice, and Workspace Studio. Note that classification label filters remain available for Drive and Gmail log events only, and Resource relation remains view-only.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgVzvxBkkEbAwnbEBmCqOfPV18GVfkN8laiW4ROpDwCJrQWRYoXHcQRQVMgZnG_jYyVSpGXUoBayLSwGGrAqjcML7bdLHM7qoQKpZY-IaLjuS56P322RPg6lHtnp0TP4S-91oG4Vku1H7YcRcKrzF1TKHlTdNu9YNFWHgKyPyXzipeB05NLfRX0eaQ3RvM/s1600/Expanded%20nested%20filtering%20across%20Google%20Workspace%20log%20events%20in%20the%20Admin%20console%20-%207452%20-%202.png) | 

- **Actor application info:** Filter by Actor application name, Actor OAuth client ID, and Impersonation across additional data sources, including Admin, Admin data action, Assignments, Calendar, Chat, Chrome, Chrome Sync, Classroom, Context-Aware Access, Data Migration, Directory Sync, Gemini App, Gemini Notebook, Groups, Groups Enterprise, Keep, Looker Studio, Meet, Multi-party approvals, and Voice.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhHNthvphX4WMDPpoE3zXp5TTuTFYWpRuuc4YxCpeHxyb-0fhMq9duxFxfNZ7r8qVYomTcovqvdiOEegxgVRoNGSX0TiGfSb0CFMLO0qIAQI8VYEIFffK2sNbAprV27q7tEGnGF3mhrvWm-0ZnB_GJ4tacK5P01xtB7FxV0c6WRludA5_OYmC85IknvPzM/s1600/Expanded%20nested%20filtering%20across%20Google%20Workspace%20log%20events%20in%20the%20Admin%20console%20-%207452%20-%203.png) | 

- **User device info:** Filter by User device ID, User device OS version, and User device type across additional data sources, including Chrome, Classroom, Contacts, Directory Sync, Drive, Gemini App, Gemini for Workspace, Groups, Keep, Looker Studio, Meet, Meet Hardware, Rule, and SAML.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiciWg3OIAHFPH72nRg-Bfty8DtblIywlVslO4ZIe3DWkwNAFe1mXDaia4nNnbYCJeZhUVf6CLSXOMsmia20Vaf5fJuzB9Foi27h2Svhet0_mwnFd0XNWq0RmAqpHwgqfGSdES3uuDwg-hnW94TgkZ-QKiPq3DIYrSSFL3-dzjBRti4jmAgz3XPCgLOhIw/s1600/Expanded%20nested%20filtering%20across%20Google%20Workspace%20log%20events%20in%20the%20Admin%20console%20-%207452%20-%204.png) | 

These expanded filters help administrators trace suspicious activity across Workspace services by isolating events linked to specific network regions, OAuth applications, resources, or managed and unmanaged devices.

### Getting started

- **Admins:** There is no admin control for this feature. Once rolled out, the nested filters appear automatically in the filter menu and condition builder for applicable log event data sources in the Admin console under **Security > Security center > Investigation tool** (or **Reporting > Audit and investigation**). Visit the Help Center to [learn more about using the security investigation tool](https://support.google.com/a/answer/7575955).
- **End users:** There is no end user setting or impact for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollout (1-3 days for feature visibility) starting on December 15, 2026

### Availability

- Available for Google Workspace editions with [Audit Log eligible editions](https://support.google.com/a/answer/7575955). Note that the security investigation tool and classification labels are available only for select editions.

### Resources

- Google Workspace Admin Help: [About the security investigation tool](https://support.google.com/a/answer/7575955)
- Google Workspace Admin Help: [Admin log events](https://knowledge.workspace.google.com/admin/reports/admin-log-events)
- Google Workspace Updates: Workspace audit logs: [New functionality and expanded event fields (March 2026)](https://workspaceupdates.googleblog.com/2026/03/workspace-audit-logs-new-functionality.html)
- Google Workspace Updates: [Workspace audit logs: New functionality and expanded event fields in the Admin console (April 2026)](https://workspaceupdates.googleblog.com/2026/04/workspace-audit-logs-new-functionality-and-expanded-event-fields-in-the-admin-console.html)
