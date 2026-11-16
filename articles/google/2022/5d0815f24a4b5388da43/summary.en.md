---
article_id: 5d0815f24a4b5388da43
source_content_hash: 1a18558a486124cb9d43227791182da636a2e3b88229c191ea897f1c903cf111
source_summary_hash: 1fa47844aada2f90d602a3649240fc6284dd5fc829a7442773ca1699bd2bbe50
generated_at: '2026-11-16T12:51:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: predicts and shares mosquito abundance information
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:51:25+00:00'
  input_hash: aea09c318ef03f342d78f9dc84496f554e1d1656fb19eecd89c24e594d882638
---

# OFF!Cast Mosquito Forecast predicts US mosquito populations on Google Cloud

SC Johnson's OFF! brand partnered with Google Cloud to launch the OFF!Cast Mosquito Forecast, which provides seven-day mosquito abundance predictions for any ZIP code in the continental United States. The model combines weather data extracted via Google Earth Engine, mosquito lifecycle knowledge, and mosquito counts from more than 5,000 locations provided by VectorBase; its accuracy was validated against six years of trapping data covering more than 33 million mosquitoes across 141 species.

## Practical use

Shows how to build a publicly available pest outbreak forecast from Earth observation data and entomological algorithms; useful for public health agencies and communities planning mosquito prevention, with a weather-app-style interface that other forecasting tools can learn from.

## Evidence and limitations

Coverage is limited to continental US ZIP codes; the blog says expansion to markets like Brazil and Mexico was planned but not implemented. The model predicts mosquito abundance, not disease transmission itself; figures are official reports at publication time.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/mosquitos-get-the-swat-with-new-forecasting-technology)
