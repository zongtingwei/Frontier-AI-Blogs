---
article_id: bb4559fb85eefb33bf8c
source_content_hash: 06ddf4a3d3c33b101c549d025dd3b9cd36e80b36abd509f8dc43a8dbd52be66d
source_summary_hash: a13f56573c035c1866d4a3712dfbfb3d6c2f2979361835319984300a17878c9c
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: There are no explicit incentives for agents to interact with objects
  in the environment;
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: f9a4ab1000368c43c05d4d70602fef2cddce42131ea48e6cef9e884f07cf13bb
---

# Emergent Tool Use from Multi-Agent Interaction

In a simulated hide-and-seek environment, agents trained only on team goals of hiding and seeking gradually developed up to six strategies and counter-strategies, including using objects to build shelters. The study used self-play with PPO, found that large-scale training was important for advancing through strategy phases, and compared the automatic curriculum arising from competition with count-based exploration. Although hide-and-seek pretraining performed better on several transfer tasks, it did not significantly improve overall performance or convergence time.

## Practical use

Offers experimental ideas for studying how multi-agent competition produces skills, and shows that skill reuse should be tested via transfer tasks rather than judging progress by complex behavior in the original environment alone.

## Evidence and limitations

Results come from a specific physics simulator, and agents may exploit environment or engine quirks; transfer benefits were limited, and whether such training yields general skills in more complex environments remains a research hypothesis.

[Source](https://openai.com/index/emergent-tool-use)
