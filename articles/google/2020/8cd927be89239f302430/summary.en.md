---
article_id: 8cd927be89239f302430
source_content_hash: 26100fe842daedfac6aeb8b03fce9928f169326f85af8131a90c9d7d0434b54b
source_summary_hash: 921aa534cf6b6517c57e37c9178985d68581fe76659ea3aa7fc9a0f802cf47f5
generated_at: '2026-11-16T12:48:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: There has been an additional delay to the turndown of the Sheets v3
  API
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:37+00:00'
  input_hash: 0480f50b8e6ce5f7c5c983fae69ea8174693cb4eb37b8f5a15c43d6b0fb5e0fe
---

# Update to the Sheets API v4 Migration Timeline

The blog updates the Sheets API v3 shutdown timeline: later notices moved the shutdown of all v3 components to August 2, 2021, after earlier extensions to June 8, 2021, January 26, 2021, and September 30, 2020. The original plan required developers to migrate applications to Sheets API v4, and from April 9, 2020 some v3 scopes could no longer be used to list a user’s spreadsheets.

## Practical use

Developers could use the timeline to adjust migration plans, check dependencies on v3 scopes, and update applications that still used v3 according to the migration guide.

## Evidence and limitations

This is an official timeline containing multiple historical delays; the final date and scope should be read from the latest update listed in the blog. The blog does not detail replacement endpoints for every v3 component or establish complete behavioral equivalence after migration.

[Source](https://workspaceupdates.googleblog.com/2020/02/sheets-api-migration-update.html)
