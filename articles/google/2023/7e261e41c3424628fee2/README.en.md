# Conflict Accounts Management helps resolve conflicting accounts faster

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-18

The blog introduces an automated workflow for converting unmanaged personal Google accounts registered with an organization’s domain into managed accounts. Admins can configure transfer invitations, the number of daily follow-up messages, actions after refusal or nonresponse, replacement with managed accounts, or preventing new accounts when unmanaged accounts exist. When an unmanaged account is replaced, its data is not imported; the user receives a temporary account address and must manually replace it with a chosen @gmail.com address.

## Practical use

It is useful for handling many personal accounts using a corporate domain, reducing manual coordination during onboarding and account migration while allowing organizations to choose transfer, replacement, or account-creation policies.

## Evidence and limitations

The preference applies only when users are provisioned through the public Directory API with resolveConflictAccount set to true. Replacement does not import the unmanaged account’s data, and the original email can no longer be used; the user receives a temporary account address and must manually replace it with a chosen @gmail.com address.

[Source](https://workspaceupdates.googleblog.com/2023/08/conflict-accounts-management-tool.html)
