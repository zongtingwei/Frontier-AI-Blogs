---
article_id: 27b4277327fc2e1e9b4d
source_content_hash: 111303e7254e9c4293725ec81c5b1b200fdebc2a7b83ff6dc95f7aa84c3ebd25
source_summary_hash: 029a2d17c2cd6e2b42767a73fb282b7e1dd158adeae9c760c44423f388070256
generated_at: '2026-11-16T12:44:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an upstream system can now tag messages as spam in the header, which
  Gmail will honor
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:38+00:00'
  input_hash: a07f0d5f7a7530f4adddb924cda47996b6540ebef2596af37fea4e41d736ffc1
---

# Enhanced Inbound Mail Gateway Functionality

The post describes two new inbound mail gateway capabilities for Google Apps: support for multiple upstream server systems to accommodate more complex network architectures, and message tagging, where an upstream system can mark messages as spam in the header for Gmail to honor, enabling full delegation of spam filtering to a third-party solution.

## Practical use

Admins can use this to design multi-tier mail processing architectures or outsource spam filtering, and to know that previously configured gateway settings would be retained after launch.

## Evidence and limitations

A 2015 feature launch note only; configuration details require the Help Center documentation referenced at the time.

[Source](https://workspaceupdates.googleblog.com/2015/06/enhanced-inbound-mail-gateway.html)
