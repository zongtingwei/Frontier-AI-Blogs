---
article_id: 8c8b67d910ad96cd3cec
source_content_hash: 7b1212fb3c1443d9b0c89bc53814ca0552ee23e537205fe5e07199dd42b170d6
source_summary_hash: 80efbc4b89fe0b5602bdfeedd7d96e47acc11996b42e1df9a906564cb5c20669
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: At test time, the agent is evaluated on never-before-seen levels.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 84e50fccaa73c787aa7c3eccea7a274a14fcaedb6be439dad9f6b427bdac15ed
---

# Quantifying generalization in reinforcement learning

The article introduces CoinRun, a procedurally generated game environment that quantifies overfitting in RL agents by separating training levels from unseen test levels. OpenAI's experiments showed a generalization gap even with 16,000 training levels, and IMPALA-CNN generalized better than baseline networks. In a fixed 500-level setting, regularization, data augmentation, batch normalization, and environmental stochasticity all helped, with environmental randomness providing the largest improvement.

## Practical use

Provides a clear train/test split for RL evaluation and a fixed-level benchmark that can be used to compare network architectures, training data scale, and generalization improvement methods.

## Evidence and limitations

The conclusions come from the specific procedurally generated game and training configurations described. Agents may still overfit badly in different environments, and the article's claims about transfer to more complex tasks are expectations without validated results.

[Source](https://openai.com/index/quantifying-generalization-in-reinforcement-learning)
