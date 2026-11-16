# Set shared drive access expirations directly in the sharing dialog

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-05

The blog introduced access expiration settings directly in the sharing dialog for shared drive files and folders, with folder expirations limited to the Viewer role. It also standardized expiration behavior in My Drive: when temporary Editor access expired, users reverted to permissions inherited from the parent folder, such as Viewer, rather than losing all file access. Gradual rollouts began November 4 and November 18, 2025, for Rapid Release and Scheduled Release domains, respectively.

## Practical use

It allows temporary collaborator permissions to expire automatically, reducing manual cleanup, while highlighting the need to account for inherited parent-folder permissions when reviewing access.

## Evidence and limitations

At the time, expirations could only be configured on the web and Android phones, not iOS. The feature was available by default without an administrator switch for the Workspace editions listed in the announcement, Google One AI Premium, Google AI Pro and Ultra, and the Gemini Business and Enterprise add-ons; the latter two had stopped being sold on January 15, 2025. Expiration did not necessarily remove all access.

[Source](https://workspaceupdates.googleblog.com/2025/11/set-sharing-expirations-files-and-folders.html)
