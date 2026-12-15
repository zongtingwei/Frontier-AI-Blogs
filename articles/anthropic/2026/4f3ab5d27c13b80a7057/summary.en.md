---
article_id: 4f3ab5d27c13b80a7057
source_content_hash: ab0ebe182eb601ab6619e98f4a46ff83446e3b4b339b71805349112df282d978
source_summary_hash: 644996e48834f2eb9795ef0c73f0db3dfc2ed5c4be88f1b96beedf255091cbca
generated_at: '2026-12-15T03:51:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Enterprise organizations can now delete Claude Tag sessions, along
  with their
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:51:58+00:00'
  input_hash: dc59b8fec85fe1d8687d66741fbe320dc86f706f571d457fa3282425b929a108
---

# Enterprise organizations could delete Claude Tag sessions

Enterprise organizations could delete Claude Tag sessions and their transcripts. They could set Retention period for Claude Tag sessions under Organization settings > Data and privacy so that sessions inactive longer than that period were deleted. To delete one session started in Slack, an administrator could send a DELETE request with its ID to the beta Compliance API endpoint. Deletion stopped any work still running, discarded unsaved output, and could not be undone.

## Practical use

Enterprise administrators can use retention settings to limit inactive session and transcript storage, or the specified API to delete an individual Slack session after preserving any needed output.

## Evidence and limitations

The capability was stated for Enterprise organizations; individual deletion was described only for Slack-started sessions and required the beta Compliance API. Deletion is irreversible, interrupts running work, and loses unsaved output.

[Source](https://claude.com/changelog/delete-claude-tag-sessions)
