# Google Vault improves Google Drive search and export: now with document ID and more shared drive options

Source: https://workspaceupdates.googleblog.com/2025/05/google-vault-search-and-export-updates-for-google-drive.html

### What’s changing

Google Vault now supports export by Google Drive document IDs. This gives a reliable search for documents where the ID or URL is known, eliminating the previous dependency for searching with collaborators and document content. Going forward, up to 1000 document IDs can be entered in the user interface or API to export targeted files within your domain.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgiRl3KMnsXsGKGVPuKAv08Iw5vh84LSFYNsm3YTp0ju4DubfmQoOpnmX_nzmLMOmRGdrc1ewPD50wUM5At99JeJAY9xS_tPPWbYQJ-sOJKRdjr00EHZidoeJyIEE6mXOo1H-zbDNBI0UJZwfxk8PxLxY7iRjz_xLdt2nWJDALYfvSYdabfIrRBzEXOrCg/s16000/unnamed%20(54).png>)

We have also added an additional option to include Shared Drive items, providing additional flexibility. Going forward, Vault admins can pick from three options in the UI or API:

- **Not Included:** This new option can be used to exclude any items in shared drives.
- **Included only if documents shared directly (not due to shared drive membership):** Include items that are shared with the account, but only if the account is not a member of the shared drive. (Previously in the UI as: "include items from shared drives" with the toggle OFF)
- **Included:** Include items in shared drives. (Previously in the UI as "include items from shared drives" with the toggle ON)

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgYP30RRx7VymrfsFnWkwFP52OLhoVp2I58w3GgTESXn6yGK7pHxFWgvnWCqFoyQoHpc-MsSAxbcUORGwK4ZmzxV6IXTPUi4-PAG6EGDuPmLhIkOfswTTVUkq2MJBhBzk2xn4gOK82XjnlCumoAmbdr_0dgekEGJ6yNmO8FShx-x2saZ0Pt0jFZd8Oa690/s16000/unnamed%20(55).png>)

### Who’s impacted

Admins

### Why it’s important

Vault is an eDiscovery and information governance tool for Google Workspace, which enables customers to retain, hold, search, and export users’ Google Workspace data. These Google Vault enhancements enhance the search and export capabilities for Drive. The new Document ID export provides an additional, direct search vector, enabling legal and IT teams to locate specific files without needing knowledge of the custodian or document's content. Furthermore, the refined shared drive inclusion options offer greater flexibility for organizations managing numerous shared drives, ensuring more precise and efficient data collection for investigations.

### Additional details

- Document ID export is only available for files within your domain. Document IDs are available in [export metadata](https://support.google.com/vault/answer/6099459#zippy=%2Cexport-contents) or can be determined from the [document URL](https://developers.google.com/workspace/docs/api/concepts/document#document-id).
- The UI and API default for Shared Drive inclusion has remained the same. The old API tags remain supported and mapped to the associated selection.

### Getting started

- **Admins:** Visit the Help Center to learn more about [using Vault to search Google Drive](https://support.google.com/vault/answer/7654308).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature visibility) beginning on May 19, 2025
- Support for the [Google Vault API](https://developers.google.com/vault/reference/rest) rollout will follow the UI rollout within 7 days.

### Availability

Available to Google Workspace

- **Business** Plus
- **Enterprise** Standard and Plus
- **Education** Fundamentals, Standard and Plus
- **Enterprise Essentials Plus**
- **Frontline** Standard and Plus
- Also available to customers with the [**Vault add-on license**](https://support.google.com/vault/answer/2462365?hl=en&ref_topic=2739742&sjid=17588551112518738201-NA)
