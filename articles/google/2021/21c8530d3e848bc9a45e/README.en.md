# Deploy and Manage Google Credential Provider for Windows Through the Admin Console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-11

Google Credential Provider for Windows (GCPW) can now be deployed and managed through the Admin console instead of by editing registry entries on each device. Administrators can download an organization-specific installer and centrally configure settings such as offline access and multiple-account management; GCPW retrieves and applies the settings when a user signs in, and console settings may take up to one hour to take effect on a device.

## Practical use

This is useful for organizations without standard software-deployment tools that need centralized Windows 10 sign-in, 2-step verification, and single sign-on configuration with less per-device maintenance.

## Evidence and limitations

The feature is administrator-focused, with no end-user impact before configuration. Admin console settings supersede registry settings, and existing installations require a token to be managed from the console. The post describes the GCPW and Windows 10 scope at that time and does not establish current product status.

[Source](https://workspaceupdates.googleblog.com/2021/01/google-credential-provider-windows-admin-console.html)
