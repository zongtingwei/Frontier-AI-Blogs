---
article_id: be172f1e770d3495539b
source_content_hash: 67a6944b6f1bdc9b21465796eef1936c601468c6dc9b0e9fb88ce763d0270477
source_summary_hash: bda073b2b7cdf953453fdbae5b37817da889318d45d0f595a64e035d8ca7c71b
generated_at: '2026-11-16T11:36:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The new grading periods endpoints allow developers to create, modify,
  and read grading periods in Classroom
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:40+00:00'
  input_hash: 028a885f2929d0853bb89c02a26072d5675646faef865c331c8dbbc0d414ef65
---

# Google Classroom API launches general availability for grading period management

The blog announced that grading period endpoints in the Google Classroom API had moved from developer preview to general availability, allowing developers to create, modify, delete, and read course grading periods. The endpoints also supported referencing and setting grading periods on CourseWork resources and applying those settings to existing assignments, enabling applications to manage course grading schedules on behalf of administrators and teachers.

## Practical use

Useful for integrating grading period management into teaching applications connected to Classroom and applying period settings to existing assignments.

## Evidence and limitations

At the time, both education leaders and educators needed a Google Workspace for Education Plus license. Application integrations involved OAuth 2.0 authorization, and administrators could restrict users in their domain from authorizing applications to access Classroom data; the article provided no API performance or educational outcome evaluations.

[Source](https://workspaceupdates.googleblog.com/2025/04/create-and-manage-grading-periods-using-google-classroom-api.html)
