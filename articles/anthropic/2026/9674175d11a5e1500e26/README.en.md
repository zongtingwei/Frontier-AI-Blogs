# Harness Design for Long-Running Application Development

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-24

Anthropic's blog describes a multi-agent harness for long-running autonomous app development, borrowing the GAN idea of a generator-evaluator setup. Four scoring criteria (design quality, originality, craftsmanship, functionality) turn subjective design judgments into scoreable items, and a three-agent system of planner, generator, and evaluator—where the evaluator tests the app live via Playwright and accepts work against sprint contracts—drives multi-hour autonomous coding. In frontend design experiments iterative scores rose steadily; in full-stack experiments with Opus 4.5 the harness output was clearly better than a single agent (e.g., a playable game core), and with Opus 4.6 the sprint structure could be removed while still running coherently for over two hours, with the evaluator still finding gaps like a stubbed audio-recording implementation.

## Practical use

Transferable practices include decomposing subjective quality into scoreable criteria with few-shot calibration of the evaluator, using an independent evaluator tuned to be skeptical to counter self-assessment leniency, connecting planning and implementation via file communication and sprint contracts, and, after model upgrades, removing components one by one to see which parts of the harness still matter.

## Evidence and limitations

Conclusions rest on the authors' small self-reported case experiments (a retro game generator, a browser DAW), at high cost (~4 hours and $124 in token costs per run); outputs still had minor layout issues, undiscovered deep bugs, and rough AI-integration UX, and the evaluator is of limited use for unverifiable dimensions like musical taste. The comparisons are the authors' subjective assessments rather than systematic benchmarks.

[Source](https://www.anthropic.com/research/harness-design-long-running-apps)
