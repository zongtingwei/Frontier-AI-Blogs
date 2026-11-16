---
article_id: d4eca9c7ce35d73e3aab
source_content_hash: 803c412925f8110808d005ce9244974f62ede6fcb74a20ab8cfd3ed6dfbb44c1
source_summary_hash: efb7014fe9df54d906bbe0f9b644eebb6bd81de8dc2667c2b4765cb2f8c7ce5b
generated_at: '2026-11-16T12:43:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: view all personal Google Accounts with email addresses that match the
  G Suite email addresses
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:08+00:00'
  input_hash: f98daced13f9ff166c759e768342e81546491cb60f51f7231291d585f22a17b8
---

# G Suite launches Transfer tool for unmanaged users to resolve conflicting accounts

The blog introduces a new Transfer tool for unmanaged users in G Suite, letting admins view all personal Google Accounts whose email addresses match their organization's G Suite addresses, email those individuals requesting conversion to G Suite accounts, and later view or cancel request statuses. If an employee accepts, the admin gains access to their data and can manage the account; if they decline or ignore the request, they are asked to rename their personal account with a different email address when a new G Suite account is created, retaining sole control over their personal data. Actions must be performed manually: requests can be sent, cancelled, and statuses downloaded for multiple users at once, but no bulk API was available at the time.

## Practical use

Helps admins identify and handle domain conflicting accounts before or during a G Suite migration, guiding transfer or rename workflows.

## Evidence and limitations

Admins only, available to all G Suite editions, extended rollout (potentially over 15 days for visibility); bulk operations via API were not yet supported, and the description reflects the blog's publication period.

[Source](https://workspaceupdates.googleblog.com/2017/02/resolve-conflicting-accounts-with-new.html)
