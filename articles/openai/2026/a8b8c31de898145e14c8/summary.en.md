---
article_id: a8b8c31de898145e14c8
source_content_hash: 47985d2cb9c603de52572f60a777b50d0396bab9dff54ec5473b4cb2152f5616
source_summary_hash: 114ea6e4d799f8f384fd0aeccdd20f667276e9e2e10b2327980c44b63db49f8f
generated_at: '2026-12-19T06:34:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: run 10,000 agents at once on investigations lasting 36-48 hours
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:25+00:00'
  input_hash: 7dc1008472b1bab22d2abaf88e9634e4551471e385d37220fcf3b92656e8e254
---

# How Third Moment Research runs 10,000 agents for 36+ hours

The post describes how AI lab Third Moment Research built a self-improving agent system using Codex, GPT-6 Astra, GPT-6 Sol, GPT-6.1 Sol, and Daybreak, running 10,000 agents concurrently on autonomous research sessions lasting 36–48 hours. In one example, Codex with GPT-5.6 analyzed thousands of simulated trajectories, and through caching optimizations and memory packing cut backtest time from about 3 hours to about 3–5 minutes while reducing token waste and context pollution. The team uses an outer harness to retry unfinished tasks or escalate them to human review, and uses Daybreak to automate penetration testing of the agent environment's security before simulations launch.

## Practical use

Shows engineering practices for long-running autonomous agent systems: using recorded simulation trajectories to locate bottlenecks, managing unfinished tasks with an outer harness, selecting models by reasoning strength per task, and designing automated security testing before large-scale agent runs.

## Evidence and limitations

The backtest speedup figures, token usage, and agent effectiveness are company-reported, based on its quantitative finance use case, with no third-party verification. The models cited reflect those used at publication time, and scaling to hundreds of thousands of collaborating agents is only a stated plan.

[Source](https://openai.com/index/third-moment-research)
