---
article_id: 916370f5795cf67b6f83
source_content_hash: d3b4b1efbe46bbdc1c278b24fc12ac7cf62048b23dfe82b44104e5f22b781837
source_summary_hash: ea73bcdd403a144c0518d342f2f13c599c7a37ba32c9554739e7a0979da3d377
generated_at: '2026-11-16T11:45:00+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: delegated users to manage contact labels on behalf of their delegator
  via contacts.google.com
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:45:00+00:00'
  input_hash: 0508856c9bc984db2d33a382fb8a5f63192e32cb9ca35674ca4eca1dfac9c029
---

# Contacts delegates can update labels and manage Other contacts

Google Contacts was being updated so delegated users could manage contact labels and “Other contacts” on behalf of a delegator directly at contacts.google.com, whereas the capability had previously been available in Gmail. The announcement said delegators would be prompted from May 2023 to review and re-approve existing delegates, and that delegates not re-approved before the stated July 2023 deadline would lose access. Administrators could also remove and re-add the Contacts delegate privilege through the Admin SDK API.

## Practical use

Organizations can let approved Contacts delegates maintain labels and Other contacts while managing authorization through re-approval and the Admin SDK API.

## Evidence and limitations

The post linked to an October 12, 2023 update for revised timing, so the dates in this original announcement may have been superseded. The capability depends on delegator approval and the required permissions.

[Source](https://workspaceupdates.googleblog.com/2023/05/contacts-delegates-can-update-labels-and-manage-other-contacts.html)
