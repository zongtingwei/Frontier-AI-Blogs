# Thinking with images

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-16

The post describes how o3 and o4-mini invoke tools during reasoning to crop, zoom, rotate, or otherwise manipulate input images, combining visual and textual information without separate specialized models. OpenAI reports they outperform predecessors on tested multimodal tasks and reach 95.7% accuracy on the V* visual search benchmark, while noting limits like redundant processing, basic perception errors, and inconsistent results across attempts.

## Practical use

Clarifies how image manipulation becomes part of the reasoning process, informing evaluation design for chart analysis, photo-based problem solving, and screenshot debugging.

## Evidence and limitations

Results come from specified benchmarks and high reasoning-effort settings, all examples were produced by o3, and some metrics were updated after system prompt changes. High benchmark scores do not guarantee reliability on arbitrary images, and the page notes both models' historical access arrangements are no longer valid.

[Source](https://openai.com/index/thinking-with-images)
