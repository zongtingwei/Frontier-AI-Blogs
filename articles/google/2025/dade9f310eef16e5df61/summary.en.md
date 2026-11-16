---
article_id: dade9f310eef16e5df61
source_content_hash: ed3e81c789ef46a15628efa175d41bdef2dde66678a33bfe9865ccda3bb29557
source_summary_hash: 6ea78ce38076306aeb21869bc9fa5bc3802c0976d4875525af73cfcef3c36458
generated_at: '2026-11-16T11:38:43+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This will not immediately change who has access to those items
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:43+00:00'
  input_hash: ccec6dedabfd3e6a870e041292bd1f31b5168b62d121fed3ad79ecd0b8709e7a
---

# Google Drive launches limited-access folders and outlines permission inheritance changes

The blog announced general availability of limited-access folders in shared drives and My Drive, allowing content with different access scopes to coexist in one directory; users unable to open a folder could still see its name. It outlined plans to standardize access restrictions by 2026, phase out “Update item only,” and apply limited access to existing items shared less broadly than their parent folders, without immediately changing who could access them but preventing subsequent parent sharing changes from propagating to those items.

## Practical use

The announcement can support reviews of folder permission inheritance, organization of sensitive materials, and checks for Drive API applications that depend on previous access behavior.

## Evidence and limitations

These were release and migration plans at the time, not confirmation that implementation has since finished. Shared drive managers and My Drive folder owners always retain access to their respective limited-access folders; restricted access does not hide folder names. The post also planned mandatory adoption of the new API behavior in February 2026 and changes to “Editors can change permissions and share” by August 2025: disabling it would still block direct sharing, but parent permission changes could propagate; existing disabled items were to receive limited access, while items with the setting disabled after August 2025 would not receive it automatically.

[Source](https://workspaceupdates.googleblog.com/2025/02/updating-access-experience-in-google-drive.html)
