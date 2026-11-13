# GPT-4 API General Availability and Deprecation of Older Models in the Completions API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-24

OpenAI announced that 8K-context GPT-4 was being opened to existing API developers with a history of successful payments, and that the GPT-3.5 Turbo, DALL·E, and Whisper APIs moved to general availability. The company recommended migrating to the Chat Completions interface, which supports system messages, function calling, and multi-turn interactions. The announcement also listed replacement arrangements for older completion models, embedding models, and the Edits API on January 4, 2024, distinguishing between automatic upgrades, manual migration, and re-fine-tuning.

## Practical use

Provides a clear index for mapping historical API dependencies and migration responsibilities, particularly useful for identifying data pipelines that require re-fine-tuning or embedding regeneration.

## Evidence and limitations

This is a historical availability and deprecation announcement; the page's update date should not be treated as the date all events occurred. The claim that structured input reduces prompt injection risk is not a security guarantee.

[Source](https://openai.com/index/gpt-4-api-general-availability)
