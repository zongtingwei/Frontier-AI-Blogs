---
article_id: a6e971bef0f177a50037
source_content_hash: 270902481ec2fa8fc0e1e8312f59c1e62aa62baa48ace73ba8096e98ad174f9d
source_summary_hash: 3b82463714127472a5ffc51d83648380056e21338d4462c661d3810234b844e3
generated_at: '2026-11-16T12:53:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google deletes the files the user owned within five days
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:28+00:00'
  input_hash: 36f4a0b0a32814dc9f00abbba69b51b97271967c407aa8498df066005cd91e8d
---

# Transfer ownership of Drive files before deleting a user

To prevent accidental deletion of Drive files when deleting a user, admins were prompted to optionally transfer ownership of files owned by that user. Admins could transfer all files the user owned, or only the shared files they owned. If a user was deleted without transferring their Drive files, Google deleted the files the user owned within five days.

## Practical use

Helps admins evaluate and transfer Drive files before deleting user accounts, avoiding loss of files owned by the deleted user.

## Evidence and limitations

Rolled out gradually on Rapid and Scheduled release tracks; the five-day deletion rule reflects the policy stated in the 2014 announcement.

[Source](https://workspaceupdates.googleblog.com/2014/07/transfer-ownership-of-drive-files.html)
