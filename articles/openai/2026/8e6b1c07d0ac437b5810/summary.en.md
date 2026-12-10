---
article_id: 8e6b1c07d0ac437b5810
source_content_hash: 6ccf638f6b40f80bed963b43db2ef0438a94d7ff76b6fcfda70081540a11afb1
source_summary_hash: 67ee48b232daec848c0a28d614326d9b9056b37cfa687c159ecade670e510f54
generated_at: '2026-12-10T07:40:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: absorbed nearly twice as much energy as the rectangular blank while
  weighing less and transmitting the same peak force
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:41:43+00:00'
  input_hash: 21f35986d2f7e4a024bd4adf722fe536aa4a27fafa337dafc107b8b428fa085e
---

# How Mazda and OpenAI are rethinking automotive design with Astra

OpenAI forward-deployed engineers worked with Mazda's crash safety and aerodynamics teams, using Astra to model in Siemens NX, mesh in HyperMesh, and run crash simulations. After dozens of iterations, Astra's crash energy absorber design absorbed nearly twice as much energy as a rectangular blank in simulation while weighing less and transmitting the same peak force. For aerodynamics, Astra tested dozens of front fascia shapes in about 24 hours, yielding a design with 12.8% lower local pressure loss, but full-vehicle high-fidelity simulation showed increased total drag, so the team then used four parallel four-agent teams to optimize the 2017 Mazda CX-5, with OpenFOAM simulations estimating a 9.3% drag reduction.

## Practical use

Shows a real AI-agent workflow in automotive engineering—autonomous modeling, meshing, simulation analysis, and iterative design—plus how to use surrogate models to bypass high-fidelity simulation bottlenecks, transferable to structural or aerodynamic optimization.

## Evidence and limitations

The energy absorption and drag reduction figures are simulation results; no real-vehicle experimental validation is reported. Local fascia improvement worsened total vehicle drag, and surrogate model error (based on DrivAerML reference vehicles) can be exploited by agents, with predictive reliability still depending on simulation data quality.

[Source](https://openai.com/index/mazda-openai-automotive-design-astra)
