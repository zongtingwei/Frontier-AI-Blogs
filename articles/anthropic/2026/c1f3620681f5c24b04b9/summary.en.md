---
article_id: c1f3620681f5c24b04b9
source_content_hash: d944a50370c8af55aa8af1a33e97fd438251a7f0faeebe5e6467f314552bc1a3
source_summary_hash: 8b410b99423f096d084d061148aff2ad71d0c7aebed29c5dc9831fc65f26e361
generated_at: '2026-12-04T12:15:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: ends their sign-in sessions and trusted devices on every browser and
  device
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:44+00:00'
  input_hash: a9f7b9bc1d2975d94032441b346a328f272c5d6f6e1a27b156179f8b4f736b8e
---

# Sign a Claude Member Out Through the Admin API

The post says Claude Enterprise administrators could sign an organization member out of Claude with one Admin API call. POST /v1/organizations/users/{user_id}/sign_out ended sign-in sessions and trusted devices across every browser and device, along with the member's OAuth tokens for the organization. The member remained in the organization and could sign in again immediately, but the call did not terminate API keys, cloud sessions already running, or scheduled routines.

## Practical use

It supports rapid session termination when a laptop is lost or an account appears suspicious, while clarifying which credentials and processes require separate review.

## Evidence and limitations

The endpoint was in beta and required the admin-user-sign-out-2026-10-08 header. API keys, active cloud sessions, and scheduled routines had to be checked and handled separately.

[Source](https://claude.com/changelog/sign-out-everywhere)
