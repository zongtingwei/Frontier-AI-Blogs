---
article_id: f40069cdeed2e027169f
source_content_hash: 435e84fffa5acb07232d65098335006c52a6af2631f0eb7df4e40b58ae6f99fb
source_summary_hash: d2c40c2919118ad14aec98d7b2aa22fe4b3afaa3efd5fbc3a1a9ddfccbde7334
generated_at: '2026-12-04T12:16:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: You can now decide what a Claude Managed Agents agent reads on the
  web
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:43+00:00'
  input_hash: 82dd39f1d818d75a3578b9f4bce2c54f3d91114c93402ff7ba5b0d12d588e7cd
---

# Claude Managed Agents adds web domain controls

The changelog introduces `allowed_domains` and `blocked_domains` settings on `web_search` and `web_fetch` to control which websites an agent reads. Sessions in self-hosted sandboxes can also attach memory stores, which Python, TypeScript, and Go workers download and synchronize; the Console session viewer adds a timeline minimap, model-request-grouped transcripts, and an Inspector for costs, raw events, tool statistics, and thread activity.

## Practical use

These controls help restrict web access, maintain sandbox memory, and diagnose session time, spending, and tool use.

## Evidence and limitations

Domain controls apply to the specified web tools, while memory-store attachment is described for self-hosted sandbox sessions.

[Source](https://claude.com/changelog/managed-agents-web-domains)
