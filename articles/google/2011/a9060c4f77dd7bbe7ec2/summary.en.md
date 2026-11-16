---
article_id: a9060c4f77dd7bbe7ec2
source_content_hash: ae97534e9928339e1bb529da6714eab03363f6fa2e80ece3b252ff4d2dcbb81f
source_summary_hash: d2960c414896c61bbf37da042dcf9f7ee00fdba0de1c27276f943d7a1defbaa2
generated_at: '2026-11-16T12:58:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The API now supports HTML-encoded strings in the Email Signature field
  as well
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:58:55+00:00'
  input_hash: 6d723993407571a81c306760224a5813070f85c086daad6605f06b114a436dad
---

# Email Settings API Supports HTML Signatures

The blog announced that the Google Apps Email Settings API now supports HTML-encoded strings in the Email Signature field. Because the API can set a default signature for users in an apps domain, administrators or developers could configure default email signatures containing HTML content through the API.

## Practical use

Useful for bulk-configuring default signatures for domain users when the signature requires HTML-encoded content.

## Evidence and limitations

The post only states support for HTML-encoded strings and does not list allowed HTML tags, rendering differences, length limits, or security behavior.

[Source](https://workspaceupdates.googleblog.com/2011/07/html-signatures-support-in-email.html)
