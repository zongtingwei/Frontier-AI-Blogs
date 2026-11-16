# Forecasting in Connected Sheets with BigQuery ML and TimesFM

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-17

The blog describes how Connected Sheets used BigQuery ML and TimesFM to let users forecast sales, demand, and other metrics directly in Sheets without writing SQL or Python or training their own models. Users could configure prediction horizons and confidence intervals from existing BigQuery datasets or custom queries, forecast multiple time series simultaneously by dimensions such as region or product, and automatically generate a chart comparing historical data with predictions for a single series.

## Practical use

It provides business users with a forecasting configuration interface inside a spreadsheet, offering a reference for sales or demand planning by region or product.

## Evidence and limitations

Google stated that TimesFM was pretrained on billions of real-world data points, but provided no accuracy figures, comparative evaluations, or specific business validation for this feature; forecasts are not observed outcomes. Availability was announced for all Workspace customers and personal Google account users, with input data coming from BigQuery datasets or queries.

[Source](https://workspaceupdates.googleblog.com/2026/02/forecast-data-in-connected-sheets-BigQueryML-TimesFM.html)
