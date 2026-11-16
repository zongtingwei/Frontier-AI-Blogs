# Google Drive Adds Admin Controls for File Sharing through Access Checker

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-01-25

Google introduced Access Checker settings in the Admin console so administrators can control the sharing options shown when users share files through Gmail links, comment mentions, protected ranges in Sheets, or Calendar invitations. Domains allowing external public sharing can choose among recipients only, recipients or their domain, or public access; domains prohibiting external public sharing can choose between recipients or their domain and recipients only. The available options are determined by the document owner’s domain policy, and sharing multiple files follows the least permissive applicable policy.

## Practical use

Administrators can constrain automatic sharing prompts to organizational policy, reducing the chance of accidental public exposure and applying the strictest rule consistently across cross-domain or multi-file sharing.

## Evidence and limitations

The feature requires domain-level administrator configuration. At launch, domains allowing external public sharing defaulted to the broadest option, while prohibiting domains defaulted to recipients or their domain. The announcement provides no data on reduced security incidents or changed user behavior.

[Source](https://workspaceupdates.googleblog.com/2016/01/increased-control-over-google-drive.html)
