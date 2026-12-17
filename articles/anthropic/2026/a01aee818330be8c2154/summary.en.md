---
article_id: a01aee818330be8c2154
source_content_hash: b0f54a0a1a1bfdfa71df4fffa5794d17b63787e23a3df9f013a10a0aa37bd114
source_summary_hash: 57e9e9d7de6c0c7a40892781427a449a3be85aac437ce42c5172961e48cb0910
generated_at: '2026-12-17T05:45:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Labs rarely share this kind of data, and Jakub’s article is a valuable
  contribution
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:45:55+00:00'
  input_hash: 139a73508e9cabf33b4e069b142fa869b12503a3dd815a87c31e3f7b8e73fa23
---

# Measuring model capabilities for pacing the frontier

Anthropic chief scientist Jared Kaplan responds to OpenAI chief scientist Jakub Pachocki’s proposal to use pretraining loss (perplexity) as a common frontier-pacing metric, publishing Anthropic’s pretraining-loss curves and internal AECI capability-index data. Kaplan identifies three drawbacks: loss misses capability gains from large-scale RL (o3 has a loss of 0.902 but an AECI of 149, above GPT-4.5’s 137 despite GPT-4.5’s lower loss); legitimate training choices can raise loss without weakening the model; and limiting only pretraining could push labs toward greater RL dependence. He says most Claude models trained this year used less than 1e26 FLOPs and recommends combining multiple metrics with embedded independent evaluators.

## Practical use

The article provides concrete examples of loss diverging from capability and discusses three strands of preliminary evidence suggesting that more pretraining and less RL may be safer, including CoT monitorability. This is useful for assessing the design of AI frontier-pacing policies.

## Evidence and limitations

Capability comparisons rely on Anthropic’s internal AECI and public ECI, while the two labs’ loss datasets and units differ and cannot be directly compared. Alignment claims, including RL optimization producing score-seeking and changes in CoT readability, rest on preliminary, indirect evidence; Kaplan says a mature science of alignment does not yet exist.

[Source](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
