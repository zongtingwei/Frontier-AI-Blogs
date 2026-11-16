---
article_id: 81f3bacc1b195030f455
source_content_hash: bba2fb0d87c26748abc576a4c82def8d3463ddabf21f9d54413f2fb0a4ee5a45
source_summary_hash: 76e464653cb4063377389124fe259dc0a68ca6a08b7b2582173a91242111bcf0
generated_at: '2026-11-16T11:38:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can migrate the files of up to 100 users at a time
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:15+00:00'
  input_hash: 3f22a3e876a98bd4083c5d6adc7f6868e2044a6aefa7d1ae0e4b721ea08f397b
---

# OneDrive-to-Google Drive migration becomes generally available with new filtering settings

The blog announced general availability of the data migration service expanded in October 2024, allowing administrators to migrate OneDrive files and their shared members’ access permissions to Google Drive for up to 100 users at a time. The release added settings to select files by date range, exclude specified formats and large files, and let Google automatically map source and target users without an uploaded identity map. Gradual rollout was scheduled to begin February 4, 2025, with visibility within 15 days, and only super administrators could perform migrations.

## Practical use

Administrators can use the announcement to plan migration batches, define file scope, and choose a user identity mapping method that reduces manual mapping preparation.

## Evidence and limitations

Each migration was limited to 100 users and the listed Workspace editions, with no end-user action required; the post provided no quantitative validation of migration duration, success rates, or actual business disruption.

[Source](https://workspaceupdates.googleblog.com/2025/02/migrate-files-from-microsoft-one-drive-to-google-drive-general-availability.html)
