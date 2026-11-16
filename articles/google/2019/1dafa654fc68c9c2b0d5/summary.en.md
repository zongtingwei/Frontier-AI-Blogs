---
article_id: 1dafa654fc68c9c2b0d5
source_content_hash: 6da3618299d5b556b53018453f5125cc615805caa3ec245d85d79dba7f936c7e
source_summary_hash: 27ca7adb0403f2a6a2b81c880a92a09ba532be19997fa02c40a898ff887950ac
generated_at: '2026-11-16T12:41:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: if a sync attempts to delete more than that percentage or amount
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:47+00:00'
  input_hash: 5d32b81d52cb636eb567584b6b5af37d9d596eb06a52353b1d896ed681a356ba
---

# Setting Group Membership Deletion Limits in Google Cloud Directory Sync

The blog describes a new GCDS feature to set group membership deletion limits, preventing accidental membership removal that could make users lose access to Drive files or Google Cloud Platform resources. Limits are optional and can be 0-100% or any number greater than 0; if a sync attempts to delete more than the set percentage or amount in any group, the sync aborts. The feature is fully available, OFF by default, settable at the GCDS group level, and requires the latest GCDS version.

## Practical use

Helps GCDS admins add a safeguard against large accidental membership deletions during directory sync.

## Evidence and limitations

OFF by default and not required; reflects the feature at the time and requires upgrading to the latest GCDS version.

[Source](https://workspaceupdates.googleblog.com/2019/11/set-group-membership-deletion-limits-in-gcds.html)
