---
article_id: 067ff432cd2f49dcaa22
source_content_hash: 3bb8c2993dc7683f3878ef9864f9b6a6c0592384f41b7e9e7d0bd24d269f500c
source_summary_hash: 6945872ea901e9f5560b17f92b64035722235481612e32a3e0783842fe426974
generated_at: '2026-12-04T12:15:55+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: If Google Cloud refuses it, Claude Code falls back to standard speed.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:56+00:00'
  input_hash: 6fe8dc93938704217ed50d27f402e0ab430327544375dc58fe90690800a43c96
---

# Claude Code Fast Mode Supported on Google Cloud

The changelog says fast mode in Claude Code was available with Claude Fable 5.2 on Google Cloud in the Global, US, and EU regions, requiring Claude Code 2.1.322 or later. If Google Cloud refused a fast-mode request, Claude Code fell back to standard speed.

## Practical use

This gave teams running Claude Code on Google Cloud the supported regions, minimum version, and fallback behavior needed to configure faster output and anticipate refused requests.

## Evidence and limitations

The announcement applied only to the listed regions and versions. A request refused by Google Cloud did not remain in fast mode and instead continued at standard speed.

[Source](https://claude.com/changelog/claude-code-fast-mode-google-cloud)
