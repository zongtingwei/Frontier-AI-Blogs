# Support for Binding Multiple Android Enterprise EMM Providers

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-02

The blog announces that Google Workspace can now bind multiple Android Enterprise Mobility Management (EMM) providers, whereas an organization previously could bind only one. Administrators can assign different EMMs to user groups, use multiple instances of the same provider, and run EMMs in parallel for phased migration; private-app availability and the access method for Managed Google Play require special attention when multiple EMMs are used.

## Practical use

This is useful for organizations with different device-management scenarios, cloud and on-premises instances, or a migration from an old EMM to a new one that needs to proceed in stages.

## Evidence and limitations

The blog recommends reviewing the effect of multiple EMM bindings on private-app availability and requires the EMM iframe to access Managed Google Play. It provides no migration-risk, capacity, or performance data.

[Source](https://workspaceupdates.googleblog.com/2023/10/bind-multiple-android-enterprise-mobility-management-providers.html)
