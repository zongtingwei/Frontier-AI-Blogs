---
article_id: 2594d9340fa69127ddbc
source_content_hash: f959a64ac390bcb72b0b2f5523f387d0033b651348653b3df809787c97e3d2f4
source_summary_hash: 962418c18802a6f90a6ba29efaf679e1f924fd8ab941a54e2a7eb42c6d9819b0
generated_at: '2026-11-16T12:45:58+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: “from:” will now return files shared with you by the specified email
  address
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:58+00:00'
  input_hash: 01fcba60556ce06a6cd9057e1171264a8ab2feb52aaeba6ed84ca7c77c5decdf
---

# Google Drive updates search operators for shared files

The blog changes Drive search operators: from: finds files shared with you by an address, to: finds files you shared with an address, sharedwith: finds files owned by or accessible to an address, and owner: continues to find files owned by that address.

## Practical use

Users can locate collaborative files more precisely by sharing direction and permission, combining sharedwith:, from:, to:, and owner: searches.

## Evidence and limitations

from: and to: searches do not return files shared before February 2021. Vault administrators were notified separately. The search behavior changed by default under the product rules reported then.

[Source](https://workspaceupdates.googleblog.com/2021/03/find-files-shared-with-you-using.html)
