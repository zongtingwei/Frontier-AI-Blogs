# Data regions support for Google Apps Script now generally available

Source: https://workspaceupdates.googleblog.com/2026/09/data-regions-support-for-google-apps-script-now-generally-available.html

Data regions are critical for helping organizations meet internal compliance, legal, regulatory, and data sovereignty obligations by controlling the geographic location of covered data at rest and through data processing. Expanding these controls to Apps Script allows organizations—including those in highly regulated industries and the public sector—to build, deploy, and automate enterprise workflows with confidence that their script data and executions remain within designated geographic boundaries.

When a data regions policy is applied to an organizational unit or group, Apps Script data storage and runtime execution adhere to the specified region:

- **Data at rest:** Script project files, code definitions, manifest configurations, trigger metadata, and key-value storage (such as Property Service and Cache Service) are stored within the designated geographic region.
- **Data processing:** Script executions, container-bound automations, and associated runtime operations are processed within the selected region.

**Note on non-regionalized services:**

As Google Apps Script transitions to a regionalized data residency model, non-regionalized Apps Script services will be disabled starting in September 2026 for organizations that turn on the Drive and Docs disablement toggle in data regions advanced settings in the Admin console. Learn more about [disabling non-regionalized services](https://knowledge.workspace.google.com/admin/compliance/set-up-advanced-settings-for-data-regions#apps-script).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9XdLJFs9agLfXE3YsXunwvLFMzy9RMI4_rvF0N39NDxHI6sniruelF6N947UxTPGrkDoKvN8pY6_AOja_ZW8EvUvWeozNMf9C3OGhQixZtVYehl8AqBiNXEwXFfI14QbVc9xG3V4XE6OeKwel2Xv5yPp6XvxDp1jNXaYx37o5e_j71tZ67fnaNMagGg0/s1600/Data%20regions%20support%20for%20Google%20Apps%20Script%20now%20generally%20available%20-%206404.gif) | 
| *Enabling Data regions support for Apps Script (Under Drive & Docs)* | 

### Getting started

- **Admins:** Apps Script automatically adheres to your existing organizational data location policies configured in the Admin console under Menu > Data > Compliance > Data Regions.
- To manage advanced controls, such as allowing or disabling features that process data outside designated regions, navigate to Data > Compliance > Data Regions > Advanced settings.
- Visit the Help Center to learn more about [choosing a geographic location](https://support.google.com/a/answer/14310028) for your data, [what data is covered by a data region policy](https://support.google.com/a/answer/14313033), and [advanced settings for data regions](https://knowledge.workspace.google.com/admin/compliance/set-up-advanced-settings-for-data-regions).
- **End users:** There is no end user setting for this feature. Script project creation and executions will automatically follow the data region policy assigned to the user by their administrator. For custom cloud logging and external services, developers can review recommendations in the [Apps Script Cloud Projects guide](https://developers.google.com/apps-script/guides/cloud-platform-projects).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- **Enterprise:** Enterprise Plus (provides in-region data storage and processing)
- **Education:** Education Standard and Education Plus (provides in-region data storage only)
- **Other Editions:** Frontline Plus (provides in-region data storage and processing)

### Resources

- Admin Help Center: [Select geographic locations for data residency](https://support.google.com/a/answer/14310028)
- Admin Help Center: [Data covered by region policies](https://support.google.com/a/answer/14313033)
- Admin Help Center: [Configure advanced regional settings](https://knowledge.workspace.google.com/admin/compliance/set-up-advanced-settings-for-data-regions)
- Admin Help Center: [Overview of Assured Controls add-ons](https://knowledge.workspace.google.com/admin/security/about-assured-controls-and-assured-controls-plus)
- Developer Documentation: [Apps Script overview and guides](https://developers.google.com/apps-script)
- Developer Documentation: [Managing Google Cloud Platform projects](https://developers.google.com/apps-script/guides/cloud-platform-projects)
