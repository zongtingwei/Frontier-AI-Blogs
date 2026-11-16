# Google Drive Changes Shared-Folder Permission Inheritance and Limited Access

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-22

The blog announced a gradual change starting September 22, 2025, removing the previous way to restrict individual files or subfolders within a shared folder and directing users to limited-access folder settings. Disabling “Editors can change permissions and share” would still block editors from sharing an item directly, but once its owner placed it in a shared folder, parent-folder access changes would propagate regardless of who made them; starting October 8, pre-existing items with the setting disabled would receive limited access to preserve owner-only sharing, while items with the setting disabled afterward would not automatically receive that protection.

## Practical use

Useful for reviewing shared-folder permission inheritance, editor sharing restrictions, and protections for existing items, and determining which access restrictions require folder-level management.

## Evidence and limitations

This was an announced system-wide logic change covering all Workspace customers, Workspace Individual subscribers, and personal accounts, with no immediate action required according to Google. Both changes beginning September 22 were scheduled to roll out over up to 15 days. The source did not detail alternative steps for restricting a single file, and disabling editor sharing should not be interpreted as preventing parent-folder permission propagation.

[Source](https://workspaceupdates.googleblog.com/2025/09/upcoming-change-to-drive-sharing.html)
