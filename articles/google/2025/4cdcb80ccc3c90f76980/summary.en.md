---
article_id: 4cdcb80ccc3c90f76980
source_content_hash: 816ca5b1402b6970ae79f9cf3230d1e9afc34f3ce3b41f367fe69e51a3f56b9c
source_summary_hash: 4f263b99e917cbe4431aa3a90b70146358ee3017446ef15f30b628a7bd29dff3
generated_at: '2026-11-16T15:50:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: predicting cellular-resolution neural activity throughout an entire
  vertebrate brain
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 7581e20881c0c090e6442cc6f3566e61e7694141d772852d288988bd307ae83b
---

# ZAPBench: A Benchmark for Whole-Brain Activity Prediction in Zebrafish (ICLR 2025)

The paper introduces ZAPBench, a benchmark for predicting future neural activity at single-cell resolution across an entire vertebrate brain. Data come from ~2 hours of light-sheet calcium imaging of a single 6-days-post-fertilization larva in virtual reality under nine visual stimulus conditions (e.g., GAIN, FLASH, TAXIS), with raw volumes of 2048×1328×72×7879 voxels (XYZT). After elastic alignment and Flood Filling Network-based voxel segmentation (~2,000 manually annotated neurons for training), activity trajectories of 71,721 neurons (ΔF/F) were extracted. The task is to predict the next 32 steps (~0.5 minutes) given short (4-step, ~4s) or long (256-step) contexts, scored by MAE, with naive mean and stimulus-induced baselines and a 70%/10%/20% train/validation/test split by condition, with the TAXIS condition held out entirely for testing. Evaluated models include Linear, TiDE, TSMixer, Time-Mix time-series models and U-Net-based volumetric video models: models generally beat the naive baselines, but the stimulus baseline remains competitive for short-context, 32-step prediction (only 53 of 120 runs exceeded it); U-Net was best overall in the short-context setting, models differed little in the long-context setting; time-series models may underuse cross-neuron information; errors cluster in the brain, with higher MAE in the dorsal anterior pallium. A synaptic-resolution EM volume of the same specimen (~190,000 candidate cell bodies) is under reconstruction and proofreading, with preliminary registration matching ~45,000 cells, enabling future integration with activity data.

## Practical use

Provides public whole-brain activity data, benchmark splits, evaluation code, and an interactive 3D visualization tool (google-research.github.io/zapbench), useful for developing and comparing neural activity prediction methods, benchmarking multivariate long-horizon time-series and volumetric video models, and as a reference pipeline for large-scale calcium imaging post-processing (elastic alignment, FFN segmentation).

## Evidence and limitations

Data come from a single larval specimen, limiting cross-individual generalization; calcium imaging is an indirect, low-pass-filtered activity measure (~1 Hz volumetric sampling, far below spike frequency) and ventral brain regions were not imaged; segmentation was not individually proofread, with some split/merge errors and vertical stripe artifacts; MAE has limited sensitivity, and the authors note an unknown irreducible stochastic error floor; behavior coverage is limited to visually evoked behaviors, and model results do not constitute causal explanations of brain function; the EM connectome was still under reconstruction at publication and not yet integrated into the benchmark.

[Source](https://arxiv.org/pdf/2503.02618)
