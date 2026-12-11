---
article_id: bb4559fb85eefb33bf8c
source_content_hash: a2371df62a3a0261d15e5f1642da8b2600d64a3828c43259b87c347d7fea40d2
source_summary_hash: c2b0c0dba631e3892bdcfd480fd6a22c0ed48ce067ca1656b806c75f8c0710d8
generated_at: '2026-12-11T03:02:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: as many as six distinct strategies emerge
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: 3e7526e36002561f230af0c1a52305a13f54c88a7439abbebd8bce3fcc7c5032
---

# Emergent tool use from multi-agent interaction

This post describes OpenAI's hide-and-seek research, where hiders and seekers trained via multi-agent self-play receive only team-based rewards with no explicit incentive to use objects, yet six strategies and counter-strategies emerge sequentially, including tool use with boxes and ramps. Training reused infrastructure from OpenAI Five and Dactyl, with entity-centric attention representations, self-play, and Proximal Policy Optimization; large batch sizes were critical to progression. The post reports that 8k and 16k batch sizes failed to reach stage 4 (ramp defense) within a given number of episodes while 32k and above did, and that larger batches mainly shortened wall-clock convergence time with little effect on sample efficiency.

## Practical use

Useful for understanding how multi-agent competition can spontaneously produce tool use via autocurriculum; the comparison with count-based intrinsic motivation, and the discussion of multi-agent evaluation metric limitations and the transfer task suite, are valuable for designing unsupervised skill learning and multi-agent environment evaluations.

## Evidence and limitations

Results come from OpenAI's simulated physics environment at the time and are a research report; transfer tests showed hiding skills were hard to generalize to other tasks with few samples, and the post itself acknowledges limited transfer. Conclusions are the authors' views and do not imply the method applies directly to real-world scenarios.

[Source](https://openai.com/index/emergent-tool-use)
