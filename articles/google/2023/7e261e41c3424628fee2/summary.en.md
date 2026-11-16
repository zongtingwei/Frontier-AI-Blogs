---
article_id: 7e261e41c3424628fee2
source_content_hash: 53f7d021e03b7d52e0fdaf08ccfa3955efcaede400ea517bb13f99b1b850777e
source_summary_hash: fc4e15e97ba4cb9eadc9ce67c7d6dd9d24323f2003cb08270716661a68155003
generated_at: '2026-11-16T12:45:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re introducing an automated workflow to help reduce the manual effort
  needed to turn unmanaged accounts
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:45+00:00'
  input_hash: 9cd6cc26020d2ae117dd96cb682961ef8be0d5adfd1236971377a9dc52ca30fe
---

# Conflict Accounts Management helps resolve conflicting accounts faster

The blog introduces an automated workflow for converting unmanaged personal Google accounts registered with an organization’s domain into managed accounts. Admins can configure transfer invitations, the number of daily follow-up messages, actions after refusal or nonresponse, replacement with managed accounts, or preventing new accounts when unmanaged accounts exist. When an unmanaged account is replaced, its data is not imported; the user receives a temporary account address and must manually replace it with a chosen @gmail.com address.

## Practical use

It is useful for handling many personal accounts using a corporate domain, reducing manual coordination during onboarding and account migration while allowing organizations to choose transfer, replacement, or account-creation policies.

## Evidence and limitations

The preference applies only when users are provisioned through the public Directory API with resolveConflictAccount set to true. Replacement does not import the unmanaged account’s data, and the original email can no longer be used; the user receives a temporary account address and must manually replace it with a chosen @gmail.com address.

[Source](https://workspaceupdates.googleblog.com/2023/08/conflict-accounts-management-tool.html)
