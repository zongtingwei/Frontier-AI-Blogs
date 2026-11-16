---
article_id: 0270150633b50edf3339
source_content_hash: 86dd9833b93a55ec6d4e08a0173f4a930c8195ff77dccc1da6a68d48ff603868
source_summary_hash: c87222eae670d5826aadc2a3783514582d308bb445b8a54788c7ce6e334840ef
generated_at: '2026-11-16T12:49:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: BAMBOO dramatically narrowed down the experimental formulation space,
  significantly accelerating the R&D process
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:49:01+00:00'
  input_hash: 5ce36c1e484d3b182fbfcfaca30be5cb56a5de8f7b40a1ff885857813eb07908
---

# ByteDance Seed and BYD Lithium Battery Launch an AI Lab for Battery R&D

This blog announces that at the Volcano Engine Force Conference on June 11, 2025, ByteDance Seed and BYD Lithium Battery agreed to build an AI+ High-Throughput Joint Laboratory combining AI for Science with high-throughput experimentation for lithium battery development. The blog reports that BYD's Megawatt Flash Charging Battery (400 km range from 5 minutes of charging) benefited from early adoption of BAMBOO, Seed's AI electrolyte framework: BAMBOO-MLFF, a machine learning force field combining MD with AI architecture (Graph Equivariant Transformer, ensemble knowledge distillation, density alignment), achieves density prediction errors as low as 0.01 g/cm³; BAMBOO-Mix, trained on 240,000 single-molecule entries, 10,000 mixed-system experimental data points, and 100,000 MD simulation results, reaches R²=0.985 for conductivity prediction and can generate candidate formulations within seconds given target conductivity (5–30 mS/cm) and anion coordination ratio (0.1–0.7). The BAMBOO-MLFF research was published in Nature Machine Intelligence.

## Practical use

Battery and electrolyte R&D teams can reference the dry-wet closed-loop workflow combining AI force fields and predictive/generative formulation design with wet experiments, and the data-compute collaboration model of the joint lab.

## Evidence and limitations

Accuracy figures are paper- and vendor-reported; the real-world efficacy of generated formulations depends on wet-lab validation, which the blog does not quantify in terms of sample size or success rate.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-and-byd-lithium-battery-partner-to-launch-ai-lab-for-battery-r-d)
