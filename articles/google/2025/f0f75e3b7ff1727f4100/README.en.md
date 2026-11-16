# FunctionGemma: Function Calling for Customized Edge Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-18

The blog introduced FunctionGemma, a version of Gemma 3 270M specialized for function calling, which translates natural language into structured API actions and can summarize results in natural language. Positioned as a foundation for further fine-tuning, it can handle local offline tasks or route complex requests to larger models. Google reported that fine-tuning increased accuracy from 58% to 85% on a held-out Mobile Actions evaluation set; the article also demonstrated offline phone actions and voice commands that invoke game functions.

## Practical use

For applications with a defined set of API actions, the Mobile Actions dataset, fine-tuning guides, and edge deployment tools provide a reference for building phone-operation or custom game-control prototypes.

## Evidence and limitations

The increase from 58% to 85% came from a specific Mobile Actions evaluation and cannot establish reliability across all devices and tasks. The model's positioning emphasizes task-specific fine-tuning. Demonstrations do not establish general-purpose agent capabilities, deterministic behavior, or complete privacy protection in every deployment.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma)
