# Gemini Robotics 2.5: Improving Robotic Dexterity, Industrial Reliability, and Safety Controls

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

The blog introduces the vision-language-action model Gemini Robotics 2.5, reporting company evaluations across about 200 tasks, including tool use and deformable-object manipulation, with success rates improving by 30%–100% depending on task type and completion speeds increasing by 20%–30% over previous baselines. In a proof of concept on a Mercedes-Benz production line, Apollo 2 combined embodied reasoning and action models to sort and kit automotive parts with a 96% success rate. The model also uses inference-time guidance to avoid physical risks and draws on Gemini 4 Argon to generate simulated practice tasks, build digital twins, and analyze failures.

## Practical use

The work offers robotics developers a reference approach for combining real demonstrations with simulation data, analyzing failures through video, and iteratively validating improvements. The industrial parts-kitting pilot illustrates how embodied reasoning and action models can divide responsibilities.

## Evidence and limitations

The results are company-reported evaluations and a production-line proof of concept; the post does not provide full sample sizes, statistical uncertainty, or long-term operating data, so they do not establish broad industrial reliability. The 99.5% jailbreak resistance rate is Gemini 4 Argon's result on a prompt benchmark, not a measure of safety in physical robot operations.

[Source](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence)
