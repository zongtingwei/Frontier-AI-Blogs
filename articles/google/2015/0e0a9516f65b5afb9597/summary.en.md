---
article_id: 0e0a9516f65b5afb9597
source_content_hash: b2e9963490e677e92e302cf50fae13e37641e2d283eab14d640a855a2a16caa5
source_summary_hash: 0c5695724e34024ac4c0fd0244ae3543988af69e1e42fff4cb044085f1050e64
generated_at: '2026-11-16T12:44:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: up to 20 named quarantines may be set up with unique quarantine criteria
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:47+00:00'
  input_hash: 08329781aaa269727a023e145d934772bc27c442df61ee2c672747091a08c244
---

# Admin Quarantine for Inbound and Outbound Email

The blog described the admin quarantine feature, which lets admins moderate messages meeting certain conditions (e.g., subject containing the word 'confidential') in their domain's mail traffic. Quarantined messages are not delivered to recipients but appear in the admin's quarantine review UI, where admins can allow delivery, deny delivery with or without a rejection notice, or take no action; unactioned messages expire and are removed after 30 days. Up to 20 named quarantines with unique criteria can be set up via mail flow policies (content compliance, objectionable content, etc.).

## Practical use

Enterprise admins can use this to design email moderation policies, configure multiple quarantines, and manually review sensitive or suspicious messages.

## Evidence and limitations

Feature description is based on the 2015 official blog; configuration steps require the Help Center documentation of that time, and current behavior may have changed.

[Source](https://workspaceupdates.googleblog.com/2015/02/admin-quarantine-for-inbound-and.html)
