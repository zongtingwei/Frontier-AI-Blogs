# Google Sheets Introduces a Gemini AI Function for Text Generation, Summarization, and Classification

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-25

The blog introduces an AI function in Google Sheets that accepts a prompt and an optional data range in a cell, allowing Gemini to generate text, summarize content, classify data, or analyze sentiment; prompt concatenation can also reference noncontiguous cells. When an explicitly referenced cell or the prompt changes, the result is marked out of sync while retaining its previous output for manual refreshing; each generation processes only the first 200 selected cells containing AI functions, after which users can select more.

## Practical use

Provides formula examples for generating personalized emails in batches, summarizing customer feedback, and classifying inquiries, along with instructions for refreshing results and generating in batches.

## Evidence and limitations

At the time, only text outputs were supported, and the post supplied no accuracy evaluation or controlled efficiency experiment. Rapid Release rollout began June 25, 2025, and Scheduled Release rollout began July 22; availability covered specified Business, Enterprise, and education add-on plans, Google AI Pro and Ultra, and previous purchasers of Gemini Business or Enterprise.

[Source](https://workspaceupdates.googleblog.com/2025/06/generate-data-with-gemini-in-google-sheets.html)
