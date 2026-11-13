---
article_id: cbda4564d170a8dfd1df
source_content_hash: aa7bcc62f8b1251d141e4f19621dfe7f6edd3b48173bef58f80c1b3b90062669
source_summary_hash: 38fe0fe31fdca0cfd93aec94a27fc6608d53573dd84cd0183f0a4402a59c880f
generated_at: '2026-11-13T10:55:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Conversations are saved to your history, your skills and connectors
  work in the browser
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: d56b17d5ff19f9c6852826b16fc833d595dd2512922aa56cbc6f8d4c2456292b
---

# The Claude in Chrome side panel is now Claude Cowork

The article describes how the Claude in Chrome side panel has been consolidated into Cowork conversations, which support saved history, skills, and connectors, and carry task context across desktop, web, and mobile apps. The extension can operate web pages using existing login states, with examples such as extracting invoices across vendor portals and building a table. It also explains the checks on autonomous actions in auto-approve mode, noting that purchases or sharing personal data still require confirmation; it was available to Max and Team users at the time, with a gradual rollout to Pro.

## Practical use

Helps determine which business systems lacking direct connectors are suitable for browser agents, and explains how cross-device task continuation and action review work.

## Evidence and limitations

The safety checks do not eliminate prompt injection risk; at the time, operating on local files and other apps still required the desktop app, the extension did not support other Chromium browsers or mobile, and it was disabled by default for Enterprise.

[Source](https://claude.com/resources/articles/cowork-chrome-side-panel)
