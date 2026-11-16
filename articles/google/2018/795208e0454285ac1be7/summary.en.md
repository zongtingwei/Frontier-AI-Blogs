---
article_id: 795208e0454285ac1be7
source_content_hash: 06b2182010e8d536573c97599487592b14ad1c2b8d730f462d42ea4b0615e1d9
source_summary_hash: 8eeca2b39350da5c09e70560ba66f24ac79b2270ec246355056f45ad0a0bb59d
generated_at: '2026-11-16T12:53:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we only scanned the message's MIME header for the attachment's filename
  extension
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:19+00:00'
  input_hash: d680c5c1ba8812d62832d1b10dbd398deb804c337737c6f3343e8afcc98b5a9b
---

# Improved attachment compliance in Gmail

The blog describes Gmail Data Loss Prevention (DLP), which lets G Suite admins scan and act on users' inbound and outbound email traffic. This launch improves attachment compliance: previously, custom file-type searches only checked the MIME header's filename extension, so renamed extensions could go unflagged; checking the 'Also match files based on file format' box now also scans attachment contents to determine file type. This applies only to custom file-type searches, as content scanning for types like Office documents, videos, and images already existed.

## Practical use

Helps admins configure stricter attachment compliance rules that detect attachments with renamed extensions, reducing data exfiltration risk; rule setup details are available in the Help Center.

## Evidence and limitations

Only covers several supported file types; rolled out to all G Suite editions in January 2018, affecting admins only; past capabilities do not reflect current service state.

[Source](https://workspaceupdates.googleblog.com/2018/01/improved-attachment-compliance-in-gmail.html)
