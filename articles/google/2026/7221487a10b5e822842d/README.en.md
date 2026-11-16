# Gemini API Prepay Billing: Balance Management and Transition to Postpaid

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-15

The blog introduced prepaid billing for the Gemini API in Google AI Studio: developers could purchase credits, make API calls against the balance, optionally enable automatic reloading when the balance was low, and view spending and remaining credits in the billing interface. At the time, access initially covered new Google Cloud Billing Accounts in the US that enabled the Gemini API, with global rollout planned over the following weeks; after establishing a consistent payment history and reaching higher Usage Tiers, developers could move future usage to standard postpaid billing to consolidate Cloud bills and obtain higher rate limits.

## Practical use

This explains budget management for prototyping and the conditions for moving from prepaid credits to postpaid billing; budgeting for automatic reloading should account for its ongoing charging mechanism.

## Evidence and limitations

The availability scope and global rollout plans described at the time do not establish current availability. The source explicitly excluded Invoiced or Offline accounts and did not specify top-up amounts, prices, or tier-upgrade thresholds.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/prepay-gemini-api)
