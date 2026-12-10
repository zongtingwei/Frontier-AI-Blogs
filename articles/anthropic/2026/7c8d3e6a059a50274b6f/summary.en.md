---
article_id: 7c8d3e6a059a50274b6f
source_content_hash: 5ef61fedb39a3c47a4575826b1376589db801a53e4add63c3d8583f9cf90cfbc
source_summary_hash: 994cbb1397fab6c288a3e5cde88af9edbefc9fa6bcded69bbd49742fed1999cf
generated_at: '2026-12-10T07:40:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you can block labeled content in the Microsoft 365 connector and in
  Claude for Microsoft 365
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:41:43+00:00'
  input_hash: e930bf9da01a493756e9f446f9a5ee1a71a435f0d455b456195ac147eea212d1
---

# Claude Enterprise supports Microsoft Purview sensitivity labels (MIP)

Claude Enterprise adds support for Microsoft Purview sensitivity labels. Admins can block labeled files and emails via the Microsoft 365 connector and Office add-ins; file inspection in reasoning hooks (beta) can allow or reject files uploaded to chats and projects based on labels or content; and Compliance API upload events now include a label ID field for SIEM ingestion. The Security Center is also generally available for Claude Enterprise, and the Admin API and Compliance API (beta) expose organizational connector configuration.

## Practical use

Enterprise security admins can connect existing MIP label policies to Claude usage: configure an Entra tenant to block content by label, set file inspection rules in their own data security tooling, create alerts for specific label IDs (e.g., Highly Confidential), and use the Security Center to review configuration against Anthropic best practices.

## Evidence and limitations

Label blocking relies on labels reported by Microsoft and does not cover all files or interfaces; file inspection is off by default for existing reasoning hooks customers and does not cover all files or Claude surfaces. The Compliance API label ID covers only some labels and uploads for Word, Excel, PowerPoint, and PDF; connector visibility does not apply to HIPAA-ready organizations. Label blocking is generally available, while file inspection, the Compliance API label ID, and connector visibility are beta, with availability varying by organization.

[Source](https://claude.com/resources/articles/microsoft-purview-sensitivity-labels)
