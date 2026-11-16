# Google AI Studio adds interaction logging and evaluation dataset exports

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-30

The blog introduced logs and datasets in Google AI Studio: enabling project-level logging records supported GenerateContent calls from a billing-enabled Cloud project without code changes, including successful and failed requests, with access to inputs, outputs, status and tool usage. Logs could be exported as CSV or JSONL datasets for prompt refinement, offline testing and batch evaluations through the Batch API; users could also choose to share specific datasets with Google for product improvements and model training.

## Practical use

Helps trace user feedback to specific model interactions and turn real usage samples into reusable evaluation baselines for comparing model choices or application logic changes before deployment.

## Evidence and limitations

Logging itself was offered at no monetary cost wherever the Gemini API was available, but required a billing-enabled project and covered only supported calls. Dataset sharing was optional, and shared content would be used for Google product development and model improvement and training.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-logs-datasets)
