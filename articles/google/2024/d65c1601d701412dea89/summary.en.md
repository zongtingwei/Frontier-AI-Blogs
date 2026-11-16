---
article_id: d65c1601d701412dea89
source_content_hash: ff8d16ce655ad5a58af0ddc9db579547e8a67cb83f70188f1886b53e6807432b
source_summary_hash: 87c5b0a84b92b59a8c0b86d09fafdb8ea0a42f098d27d4e4427885262e707136
generated_at: '2026-11-16T11:39:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: super admins can now migrate all your files and folders, as well as
  their corresponding access permissions with shared members
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:25+00:00'
  input_hash: cfe7178fa2d91d68055589182a02e458441b87370134cbb18a67e473086b156a
---

# Open beta for migrating OneDrive files to Google Drive

The blog introduces an Admin console service for migrating OneDrive files to Google Drive, allowing super administrators to migrate files, folders, and shared-member access permissions for up to 100 users at a time. Administrators connect the source account, define the user scope, and create an identity map; the console provides progress and error reports and supports delta updates for files added or changed after an earlier migration.

## Practical use

Useful for batch migration from OneDrive while preserving sharing permissions and using reports and incremental updates to reduce repeated work.

## Evidence and limitations

At the time, the feature was in open beta and could be run only by super administrators; claims about lower cost and reduced interruption describe intended use rather than independently validated results, and rollout could exceed 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/10/migrate-files-from-microsoft-one-drive-to-google-drive-open-beta.html)
