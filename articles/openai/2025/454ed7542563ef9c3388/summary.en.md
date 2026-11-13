---
article_id: 454ed7542563ef9c3388
source_content_hash: 39b1eeb52305e6f6c398f8481fe845c1887b29ec7855a06927229110e6f466d2
source_summary_hash: 8698bf26297775dcb09f2affbf0c938276d1aca091912ab8a8909a6e8b53f0a0
generated_at: '2026-11-13T10:49:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In almost every setting we study, monitoring chains-of-thought is substantially
  more effective
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: bf75611c6270921a864621ea535b5dee1d3de1a1a4d60b1604ef23aff2064504
---

# Evaluating chain-of-thought monitorability

The article introduces 13 chain-of-thought monitorability evaluations spanning 24 environments, grouped into intervention, process, and outcome properties, examining both monitor and monitored models. In the reported experiments, reading the chain of thought was generally more effective than observing only actions and answers; longer reasoning and post-hoc probing also tended to help, and two frontier RL training runs showed no clear monitorability decline. Near the tested capability levels, smaller models could trade added reasoning for better monitorability, at the cost of more inference compute or slightly reduced capability.

## Practical use

Provides an actionable taxonomy for evaluating agent oversight schemes and a research reference for weighing model scale, reasoning budget, and monitoring signals.

## Evidence and limitations

The RL conclusions come from only two training runs, and scale experiments trained each model once with in-distribution-biased capability evaluation. Benchmark realism, evaluation awareness, and uncovered behaviors limit extrapolation; chain-of-thought monitoring is not a complete or reliable safety guarantee.

[Source](https://openai.com/index/evaluating-chain-of-thought-monitorability)
