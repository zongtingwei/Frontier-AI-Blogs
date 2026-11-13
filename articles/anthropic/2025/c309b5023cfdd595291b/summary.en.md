---
article_id: c309b5023cfdd595291b
source_content_hash: b1f198006d082bd4c5fb77172c34681e0fb836114decf94a15e36f6e3938baf7
source_summary_hash: f827dc7a330a4c61ac64e29519404cc028a58674342c1e47dec38a81e7847e59
generated_at: '2026-11-13T10:56:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We conducted extensive adversarial prompt injection testing, evaluating
  123 test cases representing 29 different attack scenarios.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:34+00:00'
  input_hash: 58bababaab4632a8c289e0c9bad1f2b3751e66d3e40f7cb16cf2ff8cfb54cd5f
---

# Piloting Claude in Chrome

The article describes a pilot of a Chrome extension, initially limited to 1,000 Max users, in which Claude browses, clicks, and fills out forms on the user's behalf, with emphasis on testing prompt injection protections. Anthropic reports that after adding permissions, action confirmations, and other safeguards, the attack success rate in autonomous mode dropped from 23.6% to 11.2% across 123 test cases, and from 35.7% to 0% on a set of four browser-specific attack challenges. Later page updates additionally record expanded access, scheduled tasks, multi-tab workflows, and Claude Code integration.

## Practical use

Offers concrete security design references for browser agents, including site-level authorization, confirmation of high-risk actions, and testing against malicious instructions hidden in DOM fields, URLs, and tab titles.

## Evidence and limitations

The figures come from controlled red-team testing, and the 0% result on the challenge set does not mean prompt injection risk is eliminated; the original pilot targeted trusted users in non-sensitive environments. The page mixes initial launch content with later updates, so features and availability should be understood per stage.

[Source](https://claude.com/resources/articles/claude-for-chrome)
