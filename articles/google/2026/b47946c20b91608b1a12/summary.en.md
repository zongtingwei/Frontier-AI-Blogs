---
article_id: b47946c20b91608b1a12
source_content_hash: 147adaf72e869f8fb52b99a9bd2f561f3d769f9cd0f08cfbb76adb8d26e0a560
source_summary_hash: fe1542d389d6b1d8f3a606683aa9ee4d88a31e4c36ae74c7931916a6b86dfe6e
generated_at: '2026-11-16T11:33:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Users can now predict future sales, demand volume, or other key business
  metrics
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:40+00:00'
  input_hash: 0e1f3d5b6bee91d44de083296d1d02d1bdb0813f4dd60bd3267da98d39d2460a
---

# Forecasting in Connected Sheets with BigQuery ML and TimesFM

The blog describes how Connected Sheets used BigQuery ML and TimesFM to let users forecast sales, demand, and other metrics directly in Sheets without writing SQL or Python or training their own models. Users could configure prediction horizons and confidence intervals from existing BigQuery datasets or custom queries, forecast multiple time series simultaneously by dimensions such as region or product, and automatically generate a chart comparing historical data with predictions for a single series.

## Practical use

It provides business users with a forecasting configuration interface inside a spreadsheet, offering a reference for sales or demand planning by region or product.

## Evidence and limitations

Google stated that TimesFM was pretrained on billions of real-world data points, but provided no accuracy figures, comparative evaluations, or specific business validation for this feature; forecasts are not observed outcomes. Availability was announced for all Workspace customers and personal Google account users, with input data coming from BigQuery datasets or queries.

[Source](https://workspaceupdates.googleblog.com/2026/02/forecast-data-in-connected-sheets-BigQueryML-TimesFM.html)
