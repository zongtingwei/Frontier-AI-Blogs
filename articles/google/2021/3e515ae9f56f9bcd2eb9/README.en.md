# Update to some Google Drive file links, admin decision recommended before July 23, 2021

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-06-23

The blog announced a security update for some Google Drive files that adds a resource key to sharing links. Once applied, users who have not previously viewed a file must use a URL containing the resource key to gain access, while those who have viewed it before or have direct access are unaffected. Admins can use the Alert Center to see how many users, folders, shared drives, and files are affected, and should decide how the update is applied before July 23, 2021. Impacted end users receive email notifications starting July 26, 2021, with until September 13, 2021 to decide how the update applies to their files.

## Practical use

Admins can assess the scope of affected users and files and choose the application method in advance; developers can check that Drive API items with type=domain or type=anyone permissions and withLink=true (v2) or allowFileDiscovery=false (v3) may now require a resource key for access.

## Evidence and limitations

For education customers, end users cannot exclude their files from the update by default; personal account users can opt to remove the update, with a September 13, 2021 deadline; YouTube was rolling out a similar update for unlisted links.

[Source](https://workspaceupdates.googleblog.com/2021/06/drive-file-link-updates.html)
