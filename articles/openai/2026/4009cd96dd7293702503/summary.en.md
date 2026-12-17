---
article_id: 4009cd96dd7293702503
source_content_hash: 2d2155cc442932e01cac69eca377611734da28728bde40396876c2275c4703f0
source_summary_hash: 6d0f8bd7c0e9f2e13e212c4005cee22768ebf979ba373d55a5d49dae3f6c137d
generated_at: '2026-12-17T05:40:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a benchmark of 100 tasks that span map reconstruction, atomic model
  building
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:45+00:00'
  input_hash: 4a0db4aed42090144417d17506abcb5f5b7585fa8de93cc9400a1bb9c93ba48c
---

# Reconstructing molecular structures with AI

OpenAI and Ligo Biosciences built CryoAnalysisBench, a 100-task benchmark covering cryo-EM work: 50 density-map reconstructions, 30 atomic model builds, 10 end-to-end pipelines from raw movies to models, and 10 local resolution improvements, spanning complexes from 40 kDa to 3.4 MDa including adenovirus particles. In isolated containers without RELION, Coot, or internet access, GPT-6.2 Astra autonomously wrote GPU-accelerated code for motion correction, particle picking/classification, and refinement; on three standard samples its half-map resolutions matched deposited values within 0.1 Å (apoferritin 1.50 Å, beta-galactosidase 1.76 Å, 20S proteasome 2.03 Å), with some datasets analyzed in hours. For model building, over 80% of complexes had backbone C-alpha lDDT above 0.85, and some models showed better geometry than the deposited structures.

## Practical use

Readers get the benchmark's task design, scoring, and Astra's concrete resolution and model-quality figures with and without specialized software, helping gauge where AI agents currently stand and fall short in cryo-EM workflows, such as how early decision errors propagate through later analysis.

## Evidence and limitations

Results come from a vendor-built benchmark, not independent validation or real structural biology output; the report acknowledges Astra reached expert-level performance mainly on simpler complexes, while early missteps hurt performance on harder cases. The finding only indicates frontier AI agents are approaching practical utility.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
