# New APIs to Sign Out Users and Turn Off 2-Step Verification

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-09-14

The blog adds two endpoints to the Admin SDK Directory API: signOut lets admins programmatically sign a user out of all web and device sessions, useful when users leave the organization, a device is lost, or a user forgot to sign out of a shared device; twoStepVerification/turnOff programmatically disables 2-Step Verification and removes all 2SV methods on the account. The turnOff call may fail due to other policies such as the Advanced Protection Program or enforced 2SV. Both actions were previously available in the Admin console; the launch exposes them via API for automated offboarding workflows.

## Practical use

Admins can integrate user sign-out and 2SV disabling into automated offboarding workflows without manual console operations.

## Evidence and limitations

Google does not recommend using signOut to periodically force re-login; the Google web session control feature suits that use case; turning off 2SV can fail with an error under policies like Advanced Protection Program or enforced 2SV.

[Source](https://workspaceupdates.googleblog.com/2020/08/new-api-sign-out-2-step-verification-google.html)
