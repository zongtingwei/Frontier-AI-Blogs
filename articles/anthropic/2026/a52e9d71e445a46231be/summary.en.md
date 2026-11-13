---
article_id: a52e9d71e445a46231be
source_content_hash: 4e9910ec34e24dd534dcf6af1c5ff96f54e009443e69a50af8523c338828259d
source_summary_hash: caa3969bbf69fa8affdb8cc743ba6652b7511bea05e66a5840d202e97d158f47
generated_at: '2026-11-13T10:41:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we produced 354 binders against 14 of 15 targets using a total of 1,320
  designs.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 8f5930529abb2b94922613c7a6743513317a00c01c89d299f9fff10e7b4ec09b
---

# How Claude is accelerating protein design and analytical chemistry

The article reports two experiments. In one, Claude orchestrated specialized protein design and folding models to design binding proteins for 14 of 15 targets verified by external labs, yielding 354 binders from 1,320 designs with hit rates of 22.6% to 35.1% across settings. In the other, Opus 5 processed the NMR and LC-MS raw files of the same quality-control sample in 23 and 19 minutes respectively, with hydrogen counts and purity results close to a contract laboratory's analysis.

## Practical use

Gives researchers a reference for evaluating general-agent orchestration of specialized models, screening protein candidates, and processing raw instrument data; published prompts and experimental data support review of the workflow.

## Evidence and limitations

The binding results come from wet-lab validation and say nothing about efficacy or clinical validity; protein design relied on substantial GPU resources and the binders still need further characterization. The chemistry analysis covers a single sample, and reported turnaround times cannot be equated with human analysis time.

[Source](https://www.anthropic.com/research/Claude-accelerates-protein-design)
