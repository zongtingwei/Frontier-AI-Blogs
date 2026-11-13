---
article_id: 98ad0ce59b1168158baa
source_content_hash: 3fa4238b78772613299974e9808141241aa7113c1458503a7886a66dff61e69a
source_summary_hash: d95055f3ea50f9e7e9cb362bcf21b107e76dd190bd378fc4ae08b87d634bd022
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The AARs’ method didn’t lead to a statistically significant improvement.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:20+00:00'
  input_hash: 62e31ca44d1d07aacbca229e2908837344334369a9fbc66dc2e7bfc2e913a669
---

# Automated Alignment Researchers: Using large language models to scale scalable oversight

Anthropic ran nine Claude Opus 4.6 instances, each equipped with sandboxes, a shared forum, and evaluation tools, to autonomously explore methods for weak models to supervise stronger models. On a designated set of open-source model pairs, the automated research raised the PGR (the fraction of the gap between the weak teacher and the strong model's performance ceiling that is recovered) from a human baseline of 0.23 to 0.97, taking roughly 800 research hours and about $18,000. The best method transferred to math and code tasks with PGRs of 0.94 and 0.47 respectively, but produced no statistically significant improvement in a Claude Sonnet 4 production training trial.

## Practical use

Useful as a reference for automated research pipelines: the design uses diverse starting points, shared experimental results, independent evaluation, and held-out tasks to test whether methods generalize.

## Evidence and limitations

Weak-to-strong supervision is only a proxy task for scalable oversight, and PGR does not measure real alignment. The study deliberately chose easily auto-gradable problems, reward-hacking solutions were found and removed, and human review of methods and results is still required.

[Source](https://www.anthropic.com/research/automated-alignment-researchers)
