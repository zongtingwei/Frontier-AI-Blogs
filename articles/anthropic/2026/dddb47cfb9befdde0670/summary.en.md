---
article_id: dddb47cfb9befdde0670
source_content_hash: 27c1369258d0d9f208dd635d79c9a8eca307fe56d20bbd9b7b846a52d6cb5bf9
source_summary_hash: 0481081617fc84bcdfb3a69bd3c30f707e72537c7d76269ec2baed065448ac7c
generated_at: '2026-12-22T05:58:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 0.3% of the new model’s usage went directly to the types of capabilities
  research
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:47+00:00'
  input_hash: 96004a574d733e6c1db1c54d6fbe2713f0d92706f707b7d7adf1c953834c96df
---

# Piloting a speed limit on AI self-improvement

After completing training of its internal Model 8, Anthropic piloted a 14-day waiting period for new frontier models that advance the capability frontier: during it, the model could be used for safety work but not capability research, including finding compute multipliers, accelerating training, writing kernels, and building capability-oriented RL environments and data. Enforcement involved employee commitments, a small team answering over 95% of policy inquiries within 24 hours, and AI agents checking compliance. Preliminary results show 0.3% of Model 8's usage by compute went to capability research, versus roughly 12% for the previous Model 7 in its first 14 days—about a 98% reduction—with violations found being mostly minor and unintentional.

## Practical use

Offers reusable practices for labs designing internal waiting-period policies: distinguishing capability research from safety work by a task's primary goal, handling gray areas like reward hacking and code review, and organizing teams and agents to enforce rules. Anthropic also published a redacted version of the internal policy text, letting policymakers assess legislative feasibility.

## Evidence and limitations

The pilot covered one model over 14 days, with rules set and interpreted by Anthropic itself, and the design explicitly does not target deliberate circumvention. The 0.3% estimate excludes indirect effects from allowed work in areas like math and science later feeding into training; a rule tracking Model 8's outputs was withdrawn after the waiting period as hard to enforce reliably, and legislation still needs to resolve which models trigger a waiting period and how to draw the boundary between allowed and prohibited uses.

[Source](https://www.anthropic.com/news/piloting-a-speed-limit)
