# Introducing data import for Microsoft OneDrive: An easier, faster, and higher-fidelity migration to Google Workspace

Source: https://workspaceupdates.googleblog.com/2026/08/introducing-data-import-for-microsoft-OneDrive-An-easier-faster-and-higher-fidelity-migration-to-Google-Workspace.html

For enterprise organizations, migrating files along with their permissions to a new platform can feel daunting and risk interrupting daily business operations. To help simplify this transition, we are excited to announce general availability of Google Workspace [data import (advanced mode)](https://admin.google.com/ac/migrate/advanced) to support large-scale file migrations from Microsoft OneDrive. Just like the [other features](https://workspaceupdates.googleblog.com/2026/04/introducing-data-import-easier-faster-and-higher-fidelity-migration-to-Google-Workspace-at-no-additional-tool-cost.html) of the data import, this is available at no additional cost.

This update allows IT teams to execute large migrations efficiently, as you can import multiple concurrent batches at a time. Data import automatically adjusts import speeds to match your [Microsoft licensing tier](https://learn.microsoft.com/en-gb/sharepoint/dev/general-development/how-to-avoid-getting-throttled-or-blocked-in-sharepoint-online#application-throttling), maximizing throughput without exceeding source quotas.

Data import provides:

- **Ease of use:** A turnkey, scalable cloud-native service that can be accessed and used directly from the admin console.
- **Quicker speeds and accuracy:** Finish importing data sooner with faster migration speeds from parallelization and improved algorithms.
- **No additional cost to use:** No additional infrastructure costs during migration or licensing costs for third-party data migration tools.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhKmNjhkYJNvGmDJxcdPDKRXFT6-XcnPtFV8GY86auF5xQgr8XRPuFCvOH_83kBo_ztcyR6Sx5tpAslWTWuSOlvcoM64JL5oeyHYePhjnsU08Vu6swaEhqEAzhYekRuVl0AvgdmHm2u-mxz2Ekca08CIt7JD5sbRVy60xyWjcjMXkjLlyuAWYddYuGr35A/s1600/Introducing%20data%20import%20for%20Microsoft%20OneDrive%20An%20easier,%20faster,%20and%20higher-fidelity%20migration%20to%20Google%20Workspace%20-%206860%20-%201.png)

Additionally, customers will be able to use the [migration planning utility](https://github.com/google/migration-planner) for file migrations that will help improve their change management and data migration forecasting. The migration planning utility is available to provide source data corpus details and migration timeline estimates. This offers customers no-friction discovery and data-driven planning when undertaking large scale enterprise migrations from Microsoft 365 to Google Workspace.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi7lPT4eFzDTqRT_WhJV10D0FgonyUkbK8OEokgrEbtdGH7ka_q56RMOOWXalqQivDJi_tZzquW6AvmO4HGFP5nkMiStRv6XsYzfnRVseVNhveHa3hIy27F0n3918Nto1ZYbRsKgH0xixPhx9kFIFtbUJe9jn4Z4hHG0OCTJ8YqDQvxa9iMZjDM9h0IJCw/s1600/Introducing%20data%20import%20for%20Microsoft%20OneDrive%20An%20easier,%20faster,%20and%20higher-fidelity%20migration%20to%20Google%20Workspace%20-%206860%20-%202.png)

### Getting started

- **Admins:**
- Access data import within Google Workspace Admin console. Visit the Help Center to learn more about [migrating files from an OneDrive account to Google Workspace](https://knowledge.workspace.google.com/admin/migrate/advanced-file-import-from-OneDrive-account) via data import advanced mode. You must be a Workspace [super admin](https://support.google.com/a/answer/2405986) to perform a migration.
- Click here to access the [migration planner tool](https://github.com/google/migration-planner).
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- **Business:** Business Starter, Standard, and Plus
- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Fundamentals, Standard, and Plus
- **Other Editions:** Frontline Starter, Standard, and Plus; Essentials Starter, Enterprise Essentials, and Enterprise Essentials Plus; Nonprofit

### Resources

- Google Workspace Admin Help: [Use the advanced migration mode for OneDrive](https://knowledge.workspace.google.com/admin/migrate/migrate-exchange-online-data-in-batches)
- Google Workspace Admin Help: [Set up the Azure application for an advanced migration](https://knowledge.workspace.google.com/admin/migrate/set-up-microsoft-azure-for-onedrive)
