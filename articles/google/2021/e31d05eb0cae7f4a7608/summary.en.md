---
article_id: e31d05eb0cae7f4a7608
source_content_hash: d3d94acf4c2764b0095f2392b6a4e7e46eb85adbe9be0912377a0f174b33a147
source_summary_hash: 109b3307a98fbdd6884a741a0f52a2b5c7bbdb33564c728367f68ed1cc607235
generated_at: '2026-11-16T12:44:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: user blocks will no longer work with users in trusted domains
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:19+00:00'
  input_hash: 5bf0d5ad315d0acecb6b599ad47bae0199842bad5161d8cd910e8dbdff7f14cf
---

# Google Drive no longer blocks users in trusted domains

Google Drive updated its user-blocking rules so blocks no longer apply to users in trusted domains. Existing blocks against trusted-domain users stopped being enforced in Google Drive but continued to be enforced in other apps and services.

## Practical use

Admins can adjust trusted-domain management and Drive collaboration expectations, while users can understand where cross-domain blocking still applies.

## Evidence and limitations

The change concerns Google Drive only; other apps and services continue enforcing existing blocks. The feature rolled out by domain, with the blog describing a September 2021 schedule.

[Source](https://workspaceupdates.googleblog.com/2021/09/block-shares-google-drive-trusted-domains.html)
