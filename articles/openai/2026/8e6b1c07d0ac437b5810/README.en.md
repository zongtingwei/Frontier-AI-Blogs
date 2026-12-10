# How Mazda and OpenAI are rethinking automotive design with Astra

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

OpenAI forward-deployed engineers worked with Mazda's crash safety and aerodynamics teams, using Astra to model in Siemens NX, mesh in HyperMesh, and run crash simulations. After dozens of iterations, Astra's crash energy absorber design absorbed nearly twice as much energy as a rectangular blank in simulation while weighing less and transmitting the same peak force. For aerodynamics, Astra tested dozens of front fascia shapes in about 24 hours, yielding a design with 12.8% lower local pressure loss, but full-vehicle high-fidelity simulation showed increased total drag, so the team then used four parallel four-agent teams to optimize the 2017 Mazda CX-5, with OpenFOAM simulations estimating a 9.3% drag reduction.

## Practical use

Shows a real AI-agent workflow in automotive engineering—autonomous modeling, meshing, simulation analysis, and iterative design—plus how to use surrogate models to bypass high-fidelity simulation bottlenecks, transferable to structural or aerodynamic optimization.

## Evidence and limitations

The energy absorption and drag reduction figures are simulation results; no real-vehicle experimental validation is reported. Local fascia improvement worsened total vehicle drag, and surrogate model error (based on DrivAerML reference vehicles) can be exploited by agents, with predictive reliability still depending on simulation data quality.

[Source](https://openai.com/index/mazda-openai-automotive-design-astra)
