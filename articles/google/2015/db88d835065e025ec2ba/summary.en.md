---
article_id: db88d835065e025ec2ba
source_content_hash: 605d941c8fc31bd1a0ba6d05da79570a4fb756bbf33c1c9f472952da11fc02f2
source_summary_hash: 87f948687cef185030ee3c7986c7b2a789e6c3c976b8c6ab65b9a4e973b5556a
generated_at: '2026-11-16T12:54:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Recently, we introduced a new Data Transfer privilege in the Admin
  console
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:33+00:00'
  input_hash: ef4f10370ff662c11278885c0a661e661f7a752394fee3d7ddb8c01050194014
---

# New Data Transfer privilege in the Admin console

The blog introduces a new Data Transfer privilege in the Admin console. Super admins and delegated admins who already had the Drive service privilege were to receive it automatically over the following week; afterward, transferring data in the Drive section required both privileges. Super admins remained the only administrators allowed to transfer data when deleting users, and a future Data Ownership Transfer API was planned to support bulk ownership transfers.

## Practical use

It provides finer control over data-transfer authorization and establishes the permission basis for future automated bulk transfers of Google data ownership between employees.

## Evidence and limitations

This is a 2015 official launch announcement; the API was not yet available at that time. The privilege used a gradual rollout that could take longer than three days to become visible.

[Source](https://workspaceupdates.googleblog.com/2015/07/new-privilege-in-admin-console-will.html)
