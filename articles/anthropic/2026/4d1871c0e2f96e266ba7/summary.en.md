---
article_id: 4d1871c0e2f96e266ba7
source_content_hash: 98442d5672e0243eb3864629095a2e1401cca844e0af299b822d3fabbfb3eb66
source_summary_hash: da3785db19e124ac2bec793dea532edff4c171d55b8b4f7b7cde825c532c3aea
generated_at: '2026-12-13T12:40:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it was able to estimate the hidden data to within about 10% of the
  real UV measurements
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:30+00:00'
  input_hash: b7ef8786be17ea3eb30c3e13e39e33b323a89c3951da172ee96b3af4766b7c1a
---

# The missing map of the sky

Astrophysicists worked with Claude Science to compile public UV survey data from GALEX, Swift, and FIMS/SPEAR, applying internal calibration, cross-calibration, and coordinate merging. Using an inpainting method based on visible-light, infrared, and radio data, they predicted about one third of the sky never observed in UV, and overlaid UV brightness for over 100 million stars inferred from Gaia data. In hidden-data tests, the predictions differed from real UV measurements by about 10%.

## Practical use

The complete all-sky UV map has been publicly released and can be used for teaching to show structures such as interstellar dust, gas bubbles, and the Magellanic Clouds. It also demonstrates a workable approach to using AI agents to orchestrate multi-step astronomical data processing, including correction of airglow residuals.

## Evidence and limitations

The results are self-reported by the authors and Anthropic. The predicted regions rely on cross-wavelength statistical relationships rather than direct observations, the ~10% accuracy figure applies only to the tested conditions, and the calibration and synthesis have not undergone independent peer review.

[Source](https://www.anthropic.com/research/the-missing-map-of-the-sky)
