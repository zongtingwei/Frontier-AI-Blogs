---
article_id: e634b3a1c43c2beb03b1
source_content_hash: f2a48a1cc596a16c89a064e7f086e53b7d4eb838ce9b613c6f15d5a1da698455
source_summary_hash: 3da61fa356771f05dc248c1b9af9a6c003e6fefe753bf680a98d13115426b7cb
generated_at: '2026-11-16T12:42:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: control apps using OAuth2 to access G Suite data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:12+00:00'
  input_hash: a2250efcf32127cd431e4fd91c8d6a2bdc0479c3a47f1ac11caed424929d2b5b
---

# Managing Apps Accessing G Suite Data with New App Access Control

Google introduced app access control in the G Suite Admin console, replacing the API Permissions feature, to help admins find, assess, and control third-party and domain-owned apps using OAuth2 to access G Suite data. Admins can view app details (developer support email, privacy policy, terms), verify trusted status, set trust or limits, and restrict access to API scopes for services such as Gmail and Drive.

## Practical use

Provides admins a concrete path (Admin Console > Security > App Access Control) to audit apps users have approved and reduce company data risk.

## Evidence and limitations

The feature does not cover domain-wide delegation and service accounts, which remain managed via the Manage API Client Access page; it is on by default for all G Suite domains, with gradual rollout starting November 21, 2019 (1-15 days).

[Source](https://workspaceupdates.googleblog.com/2019/11/manage-app-access-gsuite-data.html)
