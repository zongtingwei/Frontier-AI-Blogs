---
article_id: 18f931ef096f01e0e4d5
source_content_hash: d8b501b8a72222cba1055ec006b92f04f121368aee59e16b5dd11fc0464d7bb7
source_summary_hash: dfacd1a37d83c164a7ca8c642cddb3daec5e777c2f04664e5790d52fca32cadc
generated_at: '2026-11-16T11:34:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: For shared drive folders, you can now apply an expiration date specifically
  to the Viewer role.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:56+00:00'
  input_hash: b6e38d2c258c50d79158a7f76f08f682f122ef651d478df6112c454650cb5fbc
---

# Set shared drive access expirations directly in the sharing dialog

The blog introduced access expiration settings directly in the sharing dialog for shared drive files and folders, with folder expirations limited to the Viewer role. It also standardized expiration behavior in My Drive: when temporary Editor access expired, users reverted to permissions inherited from the parent folder, such as Viewer, rather than losing all file access. Gradual rollouts began November 4 and November 18, 2025, for Rapid Release and Scheduled Release domains, respectively.

## Practical use

It allows temporary collaborator permissions to expire automatically, reducing manual cleanup, while highlighting the need to account for inherited parent-folder permissions when reviewing access.

## Evidence and limitations

At the time, expirations could only be configured on the web and Android phones, not iOS. The feature was available by default without an administrator switch for the Workspace editions listed in the announcement, Google One AI Premium, Google AI Pro and Ultra, and the Gemini Business and Enterprise add-ons; the latter two had stopped being sold on January 15, 2025. Expiration did not necessarily remove all access.

[Source](https://workspaceupdates.googleblog.com/2025/11/set-sharing-expirations-files-and-folders.html)
