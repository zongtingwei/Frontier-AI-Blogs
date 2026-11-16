---
article_id: 9450cacf86fdd783a8b6
source_content_hash: 91e5c8879e0ebee9733e878e724c669aa860de98f9ed21ee52651408455e2565
source_summary_hash: abca78e8451a375dc8140242ae0b716c5cd9c55bd606a2693159906df7004be5
generated_at: '2026-11-16T15:51:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: T5, Meena, GShard, Switch Transformer, and GPT-3—and refine earlier
  estimates
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: b5d40baef54f599a3d2edb5b5b4af9327f784b6e0bd65d379753b1bf7de150d5
---

# Carbon Emissions and Large Neural Network Training

A report by Google and UC Berkeley researchers measures training energy use and CO2e emissions for large NLP models including T5, Meena, GShard, Switch Transformer, and GPT-3. Google models were calculated from measured system power, training time, data center PUE, and local grid carbon intensity, while GPT-3 figures were supplied by OpenAI using US-average carbon intensity. Key results: T5 (11B parameters) consumed 86 MWh and emitted 47 tCO2e; GPT-3 (175B) consumed 1287 MWh and emitted 552 tCO2e; the sparse MoE model GShard-600B used only 24 MWh and 4.3 net tCO2e, roughly 55X less energy and 130X lower net CO2e than dense GPT-3. The report also corrects a previous estimate of 284 tCO2e for Evolved Transformer neural architecture search (NAS), noting it mistakenly treated a small proxy task as full-scale; actual emissions were 3.2 tCO2e, an 88X difference. It recommends papers report energy and CO2e, include efficiency in evaluation standards, and publish processor counts and training durations, working with MLPerf to add energy metrics.

## Practical use

Provides a simplified formula for computing training carbon footprints (training time × processor count × average power × PUE, times grid CO2e/KWh) plus measured average system power for TPU v2/v3, P100, and V100, usable to estimate one's own training emissions. It also shows that choosing sparse models, efficient data centers, and clean-energy regions can cut footprint by roughly 100–1000X, and flags caveats like proxy tasks when evaluating NAS costs.

## Evidence and limitations

The figures cover specific measured Google runs (and OpenAI-supplied GPT-3 data), excluding hardware manufacturing/recycling carbon and edge-device inference; CO2e depends heavily on data center location, grid mix, and clean-energy accounting, so values are hard to extrapolate to other organizations. The GPT-3 portion relies on assumptions like NVIDIA's recommended 10,000 V100s, some 2020 data center data awaited final verification, and the NAS correction covers only the Evolved Transformer case.

[Source](https://arxiv.org/pdf/2104.10350)
