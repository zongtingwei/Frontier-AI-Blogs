---
article_id: 7df5aede5692db8a4f3e
source_content_hash: 975298853edbba416e56cfdac8b5005d18854a76273fa7c966d815ea05f63655
source_summary_hash: 86f9dfbe9c2b449596c9150a65d4f2f8c8dec49ad6f1590b5057ca71252a153b
generated_at: '2026-12-04T12:16:44+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Files API, the Skills API, and Enterprise user management are now
  out of beta
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:44+00:00'
  input_hash: c7b538cb441e16b534bb739975579c37241556e73279f3f10f6b24e03c0b03e4
---

# Files, Skills, and Enterprise user management APIs leave beta

The changelog presents the Files API, Skills API, and Enterprise user management as stable APIs. Requests to `/v1/files` and `/v1/skills` no longer require beta headers but remain compatible if sent, while Admin API group and custom-role endpoints no longer require `ce-user-management`; Files also gains page-based pagination and optional expiration, after which content cannot be retrieved through the API.

## Practical use

These changes support stable integrations for files, skills, and enterprise administration, with explicit file-retention controls.

## Evidence and limitations

The expiration description only states that content becomes unavailable through the API and does not specify other storage or deletion behavior.

[Source](https://claude.com/changelog/files-and-skills-apis-out-of-beta)
