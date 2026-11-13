# Introducing Structured Outputs in the API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-08-06

Structured Outputs lets developers pass a JSON Schema via function calling or response format; it combines model training with context-free-grammar-constrained decoding so outputs conform to the specified structure. The official report says gpt-4o-2024-08-06 achieved 100% on its complex structure-following evaluation, and Python and Node SDKs support type conversion and response parsing. It suits information extraction, tool calling, and UI generation, but structural compliance does not imply content correctness.

## Practical use

Helps developers understand how Structured Outputs differs from plain JSON mode and design typed interfaces, validation flows, and handling for refusals or truncated responses.

## Evidence and limitations

The 100% refers to structural conformance on a specific official evaluation. Only a subset of JSON Schema is supported, first-time handling of a new structure adds latency, and refusals, incomplete generations, and parallel function calls still need separate handling.

[Source](https://openai.com/index/introducing-structured-outputs-in-the-api)
