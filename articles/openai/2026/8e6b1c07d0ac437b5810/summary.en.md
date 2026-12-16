---
article_id: 8e6b1c07d0ac437b5810
source_content_hash: 6ccf638f6b40f80bed963b43db2ef0438a94d7ff76b6fcfda70081540a11afb1
source_summary_hash: 98ac49d6ac790d06154d5f061416b0177f2deb5d4be27bd033d22e11143efd1d
generated_at: '2026-12-16T03:48:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: absorbed nearly twice as much energy as the rectangular blank while
  weighing less
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:32+00:00'
  input_hash: bd3a0f2ffc366983308f74a42f1c492fede4a8d887bcf53eb0ef044e091bd9a0
---

# How Mazda and OpenAI are rethinking automotive design with Astra

OpenAI and Mazda used Astra to autonomously design a crash energy-absorbing box (in simulation, absorbing nearly twice as much energy as a rectangular blank with unchanged peak force) and to optimize a front fascia panel (dozens of designs tested in 24 hours; local pressure losses reduced 12.8%, though overall vehicle drag worsened). They then ran four groups of four agents in parallel to optimize a 2017 Mazda CX-5, with long OpenFOAM simulations estimating a 9.3% reduction in vehicle drag. Astra built a surrogate model on the DrivAerML dataset, cutting drag prediction error from 5.7% zero-shot to 0.95%, and used the surrogate to explore over 1,200 designs in four hours, predicting an 8% drag reduction.

## Practical use

Shows concrete workflows for AI agents in crash-safety and aerodynamic simulation optimization (Codex skills, Siemens NX, HyperMesh, OpenFOAM), multi-agent collaboration patterns, and surrogate-model-accelerated design exploration with error figures.

## Evidence and limitations

Main results are simulation-based: for example, the fascia improvement increased rear drag in higher-fidelity full-vehicle STAR-CCM+ simulations; surrogate-based optimization risks exploiting model error; no physical wind-tunnel or real-world validation is reported. Crash energy absorption and internal benchmark scores are company-reported results.

[Source](https://openai.com/index/mazda-openai-automotive-design-astra)
