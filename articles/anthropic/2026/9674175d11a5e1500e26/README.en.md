# Harness design for long-running application development

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-24

The article explores separating generation from evaluation, using explicit scoring criteria and real browser testing to improve frontend design, then extending this to a full-stack framework with planning, generation, and evaluation agents collaborating. Early versions iterated on acceptance criteria per phase; for Opus 4.6 the authors removed phase splitting and moved evaluation to the end of the build. Case studies include a game maker and a browser-based music workstation that took about four hours and $124 in token cost, where evaluation feedback helped find and fix core interaction gaps.

## Practical use

Offers methods for long-task development: agreeing on acceptance criteria upfront, independent QA, real UI testing, and simplifying the harness step by step, while re-validating each component as model capabilities change.

## Evidence and limitations

Findings rest on the author's own cases and subjective quality judgments and cannot be generalized; the multi-agent setup is costly, still misses deep defects, and the music workstation did not reach professional product quality.

[Source](https://www.anthropic.com/research/harness-design-long-running-apps)
