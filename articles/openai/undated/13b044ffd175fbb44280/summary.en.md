---
article_id: 13b044ffd175fbb44280
source_content_hash: a98851f6fcdd01d5d205090ab4385bcf688b2edffca0a0e2fc4433684c99c924
source_summary_hash: 81ee1f089853b51d189b9b4284b2a5a2caee86fcaba520df54d442f3451d12c7
generated_at: '2026-11-13T15:33:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: where we use the maximum value across all categories as the real valued
  output and use a threshold of 0.5
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 14bf4f16d52dfd9e1fd844d67f7a27d7680c53b2b4eaa30321df9d2ea06e1284
---

# OpenAI Technical Report: Diverse and Effective Automated Red Teaming with Auto-generated Rewards and Multi-step Reinforcement Learning

The report separates automated red teaming into generating diverse attack goals with an LLM through few-shot prompting or rewriting existing datasets such as Anthropic Harmless, then automatically generating rule-based rewards (RBRs) for each goal and training an attacker with RL; to counter attack homogenization, it adds a few-shot similarity reward, a length penalty, and multi-step RL that rewards successive attacks for differing from earlier attacks in a style subspace obtained by using QR decomposition to remove the goal subspace from embeddings. Experiments used a GPT-3.5-scale attacker against GPT-4 Turbo on indirect prompt injection, with 4,664 training and 1,102 test examples, and safety jailbreaking, with 5,000 training and 654 test examples; single-step few-shot prompting produced diverse attacks with near-zero success, while conventional RL using the Moderation API as its reward approached 100% success with near-zero diversity. The proposed method substantially increased diversity while retaining high success rates, with diversity continuing to improve as inference steps increased in multi-step RL and success reaching 100% when selecting the most effective attack from each trajectory; to the authors' knowledge, this was the first automated red-teaming method for indirect prompt injection.

## Practical use

The report explains how to design automated red-teaming systems that balance attack success and diversity through goal-specific rule-based rewards, multi-step RL, and style-subspace diversity rewards. It provides implementation details, including prompt templates, reward formulas, and hyperparameters, alongside task-design ideas for indirect prompt-injection testing.

## Evidence and limitations

The findings are historical experimental results for a GPT-3.5-scale attacker targeting GPT-4 Turbo, with substantial variation between RL runs and sensitivity to reward design; diversity metrics are difficult to compare consistently, and the report considers jailbreaking and red-teaming evaluation standards immature. In safety jailbreaking, attackers often optimized the Moderation API reward while neglecting RBRs, and the highest success rate on indirect prompt injection remained below 50%.

[Source](https://cdn.openai.com/papers/diverse-and-effective-red-teaming.pdf)
