# Agentic Vision in Gemini 3 Flash: Inspecting Images Step by Step with Code

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-27

The blog introduced Agentic Vision in Gemini 3 Flash, which uses a Think, Act, Observe loop to generate and execute Python for cropping, rotating, annotating, or performing calculations on images, then returns the results to the context for further inspection. Google reported a 5–10% quality improvement across most vision benchmarks with code execution enabled; the article also cited a building-plan platform reporting a 5% accuracy improvement and demonstrated finger counting and charting data from tables.

## Practical use

The approach offers implementation ideas for identifying small text, inspecting high-resolution building plans, counting objects in images, and calculating from visual data, using image regions and code-generated results to support answers.

## Evidence and limitations

Both the benchmark improvements and the platform example are reported in the article, whose text does not provide full evaluation settings; equivalent gains cannot be assumed for every task. At the time, rotation and visual mathematics still required explicit prompting, while web search, reverse image search, and support for other model sizes remained exploratory or planned.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/agentic-vision-gemini-3-flash)
