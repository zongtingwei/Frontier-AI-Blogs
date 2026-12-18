---
article_id: bb4559fb85eefb33bf8c
source_content_hash: 2180008f3b31af5373b034d35bcd94590f9f0de4f8e1f663851284f1e6ce177d
source_summary_hash: 38cd403b654ad8f1e3b89514d7d23d2b940dd84dd5facd0bbe870a3abec28e9d
generated_at: '2026-12-18T01:59:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: agents build a series of six distinct strategies and counterstrategies
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:33+00:00'
  input_hash: 311d5eabf87b1cf4b5275fd7993747b0005855d976df56b932a380b361ca441f
---

# Emergent tool use from multi-agent interaction

OpenAI trained two competing teams of agents in a simulated hide-and-seek environment: the blue team hides from the red team's line of sight, and the red team pursues. Using only team win/loss rewards (+1 if all hiders are hidden, otherwise -1), with no direct incentive for tool use, training produced six progressively escalating strategies and counterstrategies, such as building shelters. Training used self-play with Proximal Policy Optimization, entity-centric attention representations, and the training infrastructure from OpenAI Five and Dactyl.

## Practical use

Useful for understanding how multi-agent competition spontaneously generates curriculum-like complex behavior, and for a qualitative comparison with count-based intrinsic motivation exploration methods. The blog also released a set of domain-specific transfer evaluation tasks that can serve as a reference for measuring multi-agent learning progress.

## Evidence and limitations

Results come from a specific simulated environment and large-scale training; the blog notes that large-batch training was key to reaching later strategy phases. Transfer test gains were limited, skill representations were entangled and hard to fine-tune with few samples, and the authors consider the evaluation method's signal still needing validation in more complex environments.

[Source](https://openai.com/index/emergent-tool-use)
