---
article_id: 566138e933de15aea54c
source_content_hash: 0139ec4bbd295310312990036864bdd0450dddb4ae5252983c08e80e9b841864
source_summary_hash: 3ff9255d5701381381a7b76189c10690677e8833b148b80c66833d5701257b87
generated_at: '2026-11-16T12:45:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re updating the way Google Docs renders documents
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:32+00:00'
  input_hash: 2bd9528758dc6a3b4917dd6d707aaefddda4ed119f22541cddc38a0bc5928cce
---

# Google Docs Moves to Canvas Rendering, Potentially Affecting Chrome Extensions

The blog said Google Docs would migrate over several months from HTML rendering to canvas-based rendering to improve performance and cross-platform consistency, with no expected change to Docs functionality. Some Chrome extensions that depended on document HTML structure might stop working as intended; Google recommended the Workspace Add-ons framework and said supported assistive technologies would not be affected.

## Practical use

Useful for auditing deployed extensions and moving integrations to supported Workspace APIs and integration points.

## Evidence and limitations

The post identified possible impact to some extensions but provided no list of affected extensions or performance measurements. The migration was described as a gradual plan at that time.

[Source](https://workspaceupdates.googleblog.com/2021/05/Google-Docs-Canvas-Based-Rendering-Update.html)
