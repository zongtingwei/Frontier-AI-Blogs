---
article_id: 711227a756640c610bc3
source_content_hash: c8373c01ffa7ab01edc27c8e626ccc030b65fcc8d87b812ae505b7f2866dd13a
source_summary_hash: b3118a7d45aa12ddc939fb71970c028881647ec8f378f266becf8273883c25e8
generated_at: '2026-11-16T12:55:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: giving Google Apps admins increased control over user security by allowing
  them to block access
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:55:50+00:00'
  input_hash: d45f1ccce3ab678c307f0047d3cc8483c30f687eecdb9ed6c5eaca263f8f5f5d
---

# Block Access to Less Secure Applications in the Admin Console

The blog announced that Google Apps admins could block access to applications authenticating with plain passwords via the Admin console (Security > Basic Settings > Less Secure Apps Access), changeable at any time for the whole domain or specific organizational units. Existing customers defaulted to allowing access; when blocked, users would not see the option on their My Account pages and would get an error when accessing such apps. The blog also noted that blocking would disable Google Sync/ActiveSync and stop Application-Specific Passwords (ASPs) from working for 2SV users.

## Practical use

Admins can assess the impact of blocking less secure apps on mail clients and device sync, and plan transitions for users of dependencies like Windows Phone and iOS native mail before moving to OAuth 2.0.

## Evidence and limitations

Gradual rollout, with Google recommending two weeks for changes to fully propagate; blocking also disables Google Sync/ActiveSync and ASPs for 2SV users, requiring prior assessment. Content reflects the 2015 product state.

[Source](https://workspaceupdates.googleblog.com/2015/09/block-access-to-less-secure_15.html)
