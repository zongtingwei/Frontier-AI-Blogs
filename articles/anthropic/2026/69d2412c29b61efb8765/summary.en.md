---
article_id: 69d2412c29b61efb8765
source_content_hash: 1dbc756e407ca66fdd70d22fb23d002ca7f4bbd043f69ea350d2a3e416800220
source_summary_hash: 04d18944daae944d290f863000fed5e2b39c01c538db5cc31c27a61563d56fa6
generated_at: '2026-11-13T15:23:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Fast mode was 2.3× (OpenDDE) to 6.4× (Chai-1) faster than default
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 8cc4711240e3f6b429c14ee384b082f309214d028803a9ffaec825893f9eea05
---

# Accelerating Open-Source Biomolecular Models with Claude: Exact, Fast, and Big Inference Optimizations

The report describes how an internal general-purpose Claude research model, supervised by two scientists experienced in biomolecular modeling but not inference optimization or kernel engineering, produced optimization packages for 36 implementations of more than 30 open-source biomolecular models in under four weeks, retaining original weights and offering Exact mode targeting bitwise equivalence, Fast mode trading small amounts of accuracy for speed, and Big mode reducing GPU memory use. H100 benchmarks used each unmodified model's fastest correct configuration as the default: Exact forward passes averaged 1.6× faster across 14 structure-prediction models, Fast averaged 4.1× across 13 models, and Exact achieved 1.2–5.0× speedups for genomics and protein language models; at the pair width of 128 used by most models, FlashPairformer v1 accelerated triangle attention by 2.7× and triangle multiplication by 1.7×, while FoldBench-Lite covered 13 configurations and 1,925 model–target pairs and found acceptable-interface rates of 54.8%, 55.0%, 54.5%, and 54.2% for default, Exact, Fast, and Big, respectively, with no aggregate change significantly different from zero. Big enabled accurate predictions for systems exceeding 10,000 tokens on one eight-GPU node and execution on assemblies of up to 70,320 residues, although those predictions were inaccurate; a binder-design run lasting 24 hours on one H200 achieved ipSAE scores close to an earlier campaign using approximately 100 times as many GPU-hours.

## Practical use

The results provide measured references for choosing among accuracy, speed, and GPU memory requirements when deploying structure-prediction, protein-design, genomics, and protein language models. Supplementary model versions, input sizes, timing definitions, and individual modifications support reproduction, while Big can help assess whether large systems fit on one node without implying improved model capabilities.

## Evidence and limitations

Speed and memory results apply to H100 hardware and the specified batch sizes, input sizes, and upstream versions, with Exact and Fast potentially increasing memory use to 3.2 times the default; small accuracy losses in individual models cannot be ruled out, large-system examples were selected after scoring and may partly involve training data, and all predictions far beyond training context lengths collapsed. Binder results consist only of computational scores such as ipSAE without experimental validation, do not separate the effects of model optimization from protocol simplification, and use list-price cost estimates.

[Source](https://www-cdn.anthropic.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf)
