---
article_id: 8e6b1c07d0ac437b5810
source_content_hash: 2a02d65f913e281c70721a787d73bfbcf6a8b08699f5677ca6d8384a04c37653
source_summary_hash: 52c3b55fe5068b1d9ed79b2714a9ba75d40889f9a67eadbf347fb9c5579031a3
generated_at: '2026-12-15T03:54:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: absorbed nearly twice as much energy as the rectangular blank while
  weighing less
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:27+00:00'
  input_hash: 30ee0901fa10e0fda515bdee01fb19dd14825d30e0218cd688f522d6928318c7
---

# How Mazda and OpenAI are rethinking automotive design with Astra

OpenAI's Forward Deployed Engineers worked with Mazda's crash safety and aerodynamics teams, using Astra to model in Siemens NX, mesh in HyperMesh, run crash and OpenFOAM aerodynamic simulations, and iterate autonomously. In simulation, a crash can absorbed nearly twice as much energy as a rectangular blank while weighing less, with the same peak force; a face upper panel saw dozens of designs tested in about 24 hours, reducing local pressure loss by 12.8% versus the production panel, though higher-fidelity whole-vehicle simulations showed total drag actually increased. The team also ran four groups of four agents to optimize the 2017 Mazda CX-5's aerodynamics, with OpenFOAM simulations estimating 9.3% drag reduction; after training a surrogate model on the DrivAerML dataset (400 vehicles), Astra's drag prediction error dropped from 5.7% zero-shot to 0.95%, and a four-hour search over 1,200+ designs found a design predicted to cut whole-vehicle drag by 8%.

## Practical use

Demonstrates a concrete AI-agent workflow closing the loop on design, meshing, simulation, and optimization, including parallel multi-agent collaboration, shared message boards, and surrogate models to accelerate optimization. Useful reference for engineering simulation automation and the research challenge of 'surrogate error exploitation'.

## Evidence and limitations

All reported performance gains (energy absorption, pressure loss, 9.3% and 8% drag reductions) are simulation or surrogate-model predictions, with no physical prototypes or wind tunnel validation reported; the crash can result is a single-component simulation. The case where component-level gains led to higher whole-vehicle drag shows component optimization cannot be directly extrapolated to vehicle-level benefits.

[Source](https://openai.com/index/mazda-openai-automotive-design-astra)
