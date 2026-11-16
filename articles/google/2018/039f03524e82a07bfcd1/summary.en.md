---
article_id: 039f03524e82a07bfcd1
source_content_hash: b5a8fa0e7f5d19a4bafbd3159c87fe1a6bb9a9b518e3a7715d77da58c55f241e
source_summary_hash: b9c34aec269b2a91aaa36940ba2b1adc51c2afa9b4f70824f8ddbda2a7bf66e8
generated_at: '2026-11-16T12:43:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’re removing the embedded contacts feature in Gmail
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:09+00:00'
  input_hash: 542fd850de2afe651e36de40f7e1d0d25bbc606dc6d40dc5c9884f0c47ef8f19
---

# Embedded contacts removed from Gmail; access unified via Google Contacts

The blog announced removing Gmail's embedded contacts feature from the top-left of the UI; the new Gmail already lacked it and the old UI would follow. Users would access Contacts via contacts.google.com or the app launcher. Because many customers had disabled the classic Contacts Manager without realizing users could still reach contacts via old Gmail, the classic Contacts Manager was re-enabled for all G Suite domains; domains with Contacts preview enabled were unaffected. Google recommended migrating to Contacts preview, with delegation functionality planned later that year.

## Practical use

Helps admins understand the change to contact entry points, why classic Contacts Manager access was re-enabled, and the form and consequence for forcibly disabling the classic version (users lose browser access to Contacts).

## Evidence and limitations

A 2018 announcement; feature parity (such as delegation) was still in progress and completion on schedule is not confirmed in the post.

[Source](https://workspaceupdates.googleblog.com/2018/08/access-google-contacts.html)
