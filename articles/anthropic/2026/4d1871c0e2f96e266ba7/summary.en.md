---
article_id: 4d1871c0e2f96e266ba7
source_content_hash: 65dd5d466976a782f9a9d902f6ed00dd0bd648f5475eee8b614538ee187e1779
source_summary_hash: 2d041c28a3c154660bf3b8bcf144d2916113db597e95066a028beff80930eb8f
generated_at: '2026-11-13T10:41:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Roughly a third of the sky has never been observed in UV.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:22+00:00'
  input_hash: 39f69bcae2ca0da0b3401ff08192e507ebce34244f54fab34f352cfab72f9bef
---

# The missing map of the sky

The author describes using Claude Science to integrate ultraviolet survey data, performing internal calibration and cross-instrument alignment and predicting UV-blank regions covering roughly a third of the sky from visible, infrared, and radio observations. In a test that masked existing observations, the model after iteration kept prediction errors within about 10% of real measurements, and the map adds the UV contribution of over 100 million stars inferred from Gaia data. The map went through more than a dozen revisions and provides observed and predicted markers along with uncertainty information.

## Practical use

Offers a reference process for multi-source science data integration, masked validation, and uncertainty display, and the map can support teaching by showing galactic structures revealed across different bands.

## Evidence and limitations

The filled-in regions are computational predictions, not new UV observations, and the roughly 10% result comes from masking tests over areas with existing observations. Agent review missed atmospheric airglow residuals, which still required expert visual inspection to find and correct.

[Source](https://www.anthropic.com/research/the-missing-map-of-the-sky)
