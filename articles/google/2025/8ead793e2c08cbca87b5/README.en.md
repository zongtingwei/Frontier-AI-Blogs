# Gemini API expands JSON Schema support and property ordering for Structured Outputs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-05

The blog announced expanded JSON Schema support for all actively supported Gemini models at the time, enabling Pydantic and Zod to work directly with the API and adding support for unions, recursive references, numeric bounds, null values and tuple-like arrays. Gemini 2.5 and later models also preserved the schema's key order in their outputs, including through the OpenAI compatibility API; partner examples covered brand-attribute extraction and automated assistant configuration in multistage model pipelines.

## Practical use

Offers interface-design guidance for data extraction, database population and structured data exchange between agents, with an example of defining and validating outputs using Pydantic.

## Evidence and limitations

Schema conformity does not establish factual correctness. The article provides no comprehensive JSON Schema compatibility testing, and partner descriptions of reliability and cost benefits lack quantified comparative results.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-structured-outputs)
