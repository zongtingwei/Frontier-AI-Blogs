# Google Workspace Guest Accounts for Collaboration with Non-Workspace Users

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-30

The blog announced the general availability of guest accounts, allowing organizations to invite external non-Workspace users through Chat and apply security and data-protection policies across collaboration in Docs, Slides, Drive, Sheets, and Meet. Each guest received a unique account in the host domain and was placed in a dedicated Workspace Guests organizational unit; administrators controlled invitations, lifecycle, and policies such as two-step verification. The organization retained ownership of domain data, while guests could not create or own new Drive files. A November 17, 2026 update stated that the guest-creation API had moved from Beta to general availability.

## Practical use

Administrators could use the post to configure external chat, guest invitations, the dedicated organizational unit, and trusted domains, and to identify guests through the Directory API field is_guest_user; user.list included guests by default. Eligible users invited guests through direct messages or Chat Spaces, and guests registered through an email invitation.

## Evidence and limitations

Availability was limited to the listed Business and Enterprise Starter, Standard, and Plus editions, and guests had limited capabilities. Collaboration with external Workspace users and consumer Google accounts remained unchanged. Trusted domains prevented collaboration with consumer Google accounts, and guests were not automatically provisioned to third-party SAML applications supporting automated user provisioning.

[Source](https://workspaceupdates.googleblog.com/2026/03/introducing-guest-accounts.html)
