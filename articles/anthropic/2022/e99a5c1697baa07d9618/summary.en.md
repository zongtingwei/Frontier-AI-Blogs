---
article_id: e99a5c1697baa07d9618
source_content_hash: 5fa88753f3dd5c1b0985264f71ea35a55bcedd3903f74b39a816033110d24e30
source_summary_hash: 03ad5da93555f498ac7baa4ec184cfad1f71190ca69e00f48001d3fe4e8822b8
generated_at: '2026-11-13T10:56:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The process involves both a supervised learning and a reinforcement
  learning phase.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:20+00:00'
  input_hash: 0f35eee7a140c7689ce61b7b6ef15926fb799ef7198fd9e02a9ef516ea7a0158
---

# Constitutional AI: Harmlessness from AI Feedback

The research summary describes Constitutional AI, a method where a list of human-provided principles guides the model's self-improvement without manual labeling of which outputs are harmful. In the supervised learning phase, the model generates self-critiques and revised responses, which are then used for fine-tuning; in the reinforcement learning phase, the model compares responses to train a preference model, whose reward signal drives RLAIF. The authors report that the resulting assistant can explain its objections to harmful requests rather than simply refusing, and that the reasoning approach also improves human-evaluated performance and transparency.

## Practical use

It offers a two-stage workflow for reducing human labeling needs in harmlessness training and shows how explicit principles can be converted into revision data and preference feedback.

## Evidence and limitations

Only a summary was available, with no quantitative results or complete failure cases. Avoiding human harmlessness labels does not mean zero human oversight, and the reported results do not guarantee universal harmlessness.

[Source](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
