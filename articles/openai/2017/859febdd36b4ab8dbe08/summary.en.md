---
article_id: 859febdd36b4ab8dbe08
source_content_hash: 07afbf1c55a32e30b47d9e98b30c89c131e9dc0f7fb1da869bce892a26a7e419
source_summary_hash: f5be6df890b2ee65665fd6523c07f60821e2203b3e928f16d9949f48ccf4ea19
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we enhance our critics so they can access the observations and actions
  of all the agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 5cc67f18dccbb350ad639541a135e052f721824ea79d201ec450b84127d46e25
---

# Learning to Cooperate, Compete, and Communicate

The article introduces MADDPG, a multi-agent algorithm using centralized training with decentralized execution. During training, each agent's individual critic can access all agents' observations and actions; at test time no central critic is needed, and agents act based on their own observations and predictions of other agents' behavior. OpenAI reports that the method outperformed DDPG on all tested tasks, demonstrating cooperative chasing, information passing, and collision avoidance behaviors.

## Practical use

Helps readers understand the difficulty posed by other agents' changing policies in multi-agent training, and how a centralized critic provides more effective learning signals for cooperation and communication.

## Evidence and limitations

Evidence is limited to the simulated tasks in the article, with no complete numerical or statistical details; it does not support inferring that multi-agent systems at arbitrary scales or in arbitrary real environments will learn stably.

[Source](https://openai.com/index/learning-to-cooperate-compete-and-communicate)
