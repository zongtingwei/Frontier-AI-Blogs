---
article_id: 93b9e6631e545941dd44
source_content_hash: 7d19ffeb66842a068d0037b314d71b89d052720101bac3feaeeb380752c60e97
source_summary_hash: dea86a31dbccca6b0004f7ad2139a47b47a60782dcccae96d6c1d025aef35da8
generated_at: '2026-11-16T11:35:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: so that admins can convert decrypted Google Sheets into a Microsoft
  Excel file.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:23+00:00'
  input_hash: 970d5e74fe64f72c7c74ddc20cdc5770e33baec012a91b55039679b3d3feee13
---

# Tool for Converting Exported Client-Side Encrypted Google Sheets to Excel Becomes Generally Available

The blog introduced full conversion-tool support for turning Google Sheets into Microsoft Excel files after administrators export client-side encrypted content through Vault or the Takeout data export tool and decrypt it, supporting eDiscovery and data portability. The feature was provided by default for organizations with client-side encryption set up and configured at the organizational unit level; gradual rollouts were scheduled to start on September 4 and September 18, 2025, for Rapid and Scheduled Release domains, respectively.

## Practical use

Useful for planning the export, decryption, and format-conversion workflow for sensitive spreadsheets so exported data can be accessed and analyzed in Microsoft Excel.

## Evidence and limitations

Export and decryption must precede conversion, and end users need take no action. Eligible plans were Enterprise Plus, Education Standard and Plus, and Frontline Plus; the source provides no evaluation of conversion fidelity, formula compatibility, or performance.

[Source](https://workspaceupdates.googleblog.com/2025/09/client-side-encryption-full-sheets-support.html)
