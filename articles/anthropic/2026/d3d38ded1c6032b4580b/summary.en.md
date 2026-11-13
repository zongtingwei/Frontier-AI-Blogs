---
article_id: d3d38ded1c6032b4580b
source_content_hash: 355676d777593f7cb65ec373c70f610f88a4b210c873b5df9b9aa4e33cb5a485
source_summary_hash: 6fba7878b45b814d23db21bc434e0c335a6cf1cdb7ac29db47ba2e1a62610429
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These labs generated over 16 million exchanges with Claude through
  approximately 24,000 fraudulent accounts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:14+00:00'
  input_hash: 12f2b5d35b7a4ea2943a25854fc8d6456b6f2f94e954572ea89e14dfa5e76e96
---

# Detecting and preventing distillation attacks

Anthropic alleges that DeepSeek, Moonshot, and MiniMax conducted over 16 million interactions with Claude through roughly 24,000 fraudulent accounts to extract capabilities like reasoning, tool use, and coding, attributing the activity via request metadata, network infrastructure, and traffic patterns. The article distinguishes normal distillation from rule-violating capability extraction, describes behavioral detection, intelligence sharing, access controls, and output protections, and makes policy judgments on security risks and export controls.

## Practical use

Gives model-serving operators detection cues such as cross-account coordination, repeated task structures, and capability-concentrated traffic, along with one platform's protective approach.

## Evidence and limitations

The attribution, scale, and violation claims come solely from Anthropic's report, without independently verifiable complete logs; the downstream security risk and export-control arguments are not verified concrete harm outcomes.

[Source](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)
