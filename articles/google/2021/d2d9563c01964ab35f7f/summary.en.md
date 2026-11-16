---
article_id: d2d9563c01964ab35f7f
source_content_hash: c3f6fef421c08ecf09cce21863026b73901908def08694a78635719d30599bb4
source_summary_hash: c0650c34a94deef571c59c80c174a53010ff283ffa298a677d5fab532ebe554c
generated_at: '2026-11-16T12:41:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Up to 1000 delegates may be configured as delegates for the purposes
  of setting up access control
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:12+00:00'
  input_hash: 1211d34c7b2cf0040145e02cbb257ecf53b59b454553baf704f7dd21dd987b67
---

# Expanding the Gmail delegate limit

Google expanded the Gmail delegate limit from 25: up to 1000 delegates may be configured for access control, with up to 40 configured users concurrently accessing the account under typical usage; heavy usage such as high-frequency scripting reduces concurrency. Contacts delegation management is now available programmatically via the Contacts API, though Contacts delegation remains limited to 25 delegates per user.

## Practical use

Admins and developers can learn the new limits, concurrency constraints, and API-based management; Google still recommends dedicated ticketing systems for high-volume sales or support operations, not Gmail.

## Evidence and limitations

Available to Google Workspace and G Suite editions, not personal accounts; gradual rollout up to 15 days starting January 12, 2021; all other Gmail limits and policies continue to apply.

[Source](https://workspaceupdates.googleblog.com/2021/01/expanding-gmail-delegate-limit-to-1000.html)
