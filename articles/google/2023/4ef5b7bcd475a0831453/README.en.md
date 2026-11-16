# Bard Uses Implicit Code Execution to Improve Logic and Mathematical Responses

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-07

The blog introduced implicit code execution for Bard. The system identifies prompts suited to computation, writes and runs code in the background, and uses the result to answer, addressing the weakness of next-word-predicting language models in reasoning and mathematics. Google reported an approximately 30% accuracy improvement on computational word and math problems in its internal challenge datasets. The same update allowed generated tables to be exported directly to Google Sheets.

## Practical use

It explains a hybrid approach combining language models with conventional code execution and gives examples involving prime factors, savings growth, string reversal, and table export.

## Evidence and limitations

The roughly 30% improvement comes only from Google’s internal challenge datasets, without an external evaluation or complete test setup. Bard could still fail to generate code, generate incorrect code, or omit executed code from its response, so correctness is not guaranteed.

[Source](https://blog.google/innovation-and-ai/products/bard-improved-reasoning-google-sheets-export)
