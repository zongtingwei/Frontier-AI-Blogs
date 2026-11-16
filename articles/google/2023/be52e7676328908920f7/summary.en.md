---
article_id: be52e7676328908920f7
source_content_hash: 840cb76d67ef1ae361fa80a444c76633a0e454d7e6ea4a2515f7703fa0966cf9
source_summary_hash: a4d77f4703c71b64a4975e3b485deacf10b7f8ef4991bfbd8f12b9bb440ceaf5
generated_at: '2026-11-16T11:05:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GraphCast provided more accurate predictions on more than 90% of 1380
  test variables
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:50+00:00'
  input_hash: 4a63041d0c2daea2c872a7a819fd93abb4736f668d5633208a42bc62cf933627
---

# GraphCast: a faster, more accurate AI model for global weather forecasting

The blog introduces GraphCast, published in Science: a graph neural network (GNN) model trained on four decades of ERA5 reanalysis data from ECMWF, forecasting temperature, wind, pressure and other variables at 0.25-degree resolution (about 28km at the equator), rolled forward in 6-hour steps up to 10 days. It outperformed the gold-standard HRES on over 90% of 1380 test variables and lead times (99.7% within the troposphere), and generates a 10-day forecast in under a minute on a single TPU v4 versus hours on supercomputers for HRES. The code is open sourced, and ECMWF is running a live experiment on its website.

## Practical use

Researchers can learn the ML-based forecasting architecture (GNN; inputs require only the weather states 6 hours ago and now), benchmark comparisons against NWP, and extended applications in cyclone tracking, atmospheric rivers, and extreme heat identification; the open-source code can be reused directly.

## Evidence and limitations

Performance figures come from the paper's specified test evaluations; GraphCast's training relies on ERA5 reanalysis data (itself built on traditional NWP), its severe-event identification was not explicitly trained but discovered in post-hoc analysis, and adaptation to evolving climate patterns depends on future data quality.

[Source](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting)
