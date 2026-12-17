---
article_id: d253a1250989e2b9ed4c
source_content_hash: 7d162750418738d6cd3eb9d270a825150bd8499b77d111828db9730c7eb4027a
source_summary_hash: b20c20fd8f69fd8d21e8527956a0b8eb3200b200dd6293ebebe291129efe0545
generated_at: '2026-12-17T05:41:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: saw roughly a 25% decrease in error rates and a 20% decrease in p95
  latency
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:48+00:00'
  input_hash: c6e780845c7c8ed5ed441adae9ce6f0bf5426d337f523e5000fd0f56601fefc6
---

# Long Lake ships specialized agents in a day with the Agents API

Long Lake built a managed agent solution within its Nexus platform, using the OpenAI Agents API to drive a Codex harness while keeping execution and orchestration on its own infrastructure. Engineers define a new agent with a few dozen lines of configuration code and inherit a full production stack including streaming, webhooks, prewarmed sessions, and isolated execution environments, going from idea to production in under a day. The company reports that migrating one agent to the Agents API architecture reduced error rates by roughly 25% and p95 latency by 20%.

## Practical use

Shows how to quickly build specialized agents for multiple industries using a managed harness plus configuration, and illustrates the trade-off of combining managed infrastructure with self-controlled execution.

## Evidence and limitations

The figures are Long Lake's self-reported results from a single use case, limited to its scenarios serving 40 service-based enterprises; the 25% and 20% improvements reflect one agent's before-and-after comparison and may not generalize.

[Source](https://openai.com/business/customer-stories/long-lake-agents-api)
