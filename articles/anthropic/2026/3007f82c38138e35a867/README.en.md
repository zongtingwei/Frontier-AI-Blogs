# Building strong safety evaluations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

Anthropic's blog presents systematic guidance for building AI safety evaluations, covering team composition (combining domain and methodology experts), sandboxed isolation, evaluation design (distinguishing observational from causal questions, ensuring construct validity and result generalization), execution (avoiding data contamination and reward hacking, calibrating LLM graders), preregistered analysis plans, and full statistical reporting with confidence intervals, configuration documentation, and responsible disclosure of flaws. As an example, after Claude Fable 5.1 flagged issues in a suicide/self-harm evaluation, a system-prompt change raised the appropriate-response rate on claude.ai from 60% (API) to 94%.

## Practical use

Offers an actionable checklist for teams building or relying on safety evaluations: avoiding tests that are too easy or too hard, calibrating graders with human labels, sample-size guidance (at least 100 items for complex multi-turn evaluations, at least 1,000 for simple single-turn ones), and reporting uncertainty.

## Evidence and limitations

The blog reflects Anthropic's own experience and company-reported data from its system cards (e.g., response-rate differences of up to 34 percentage points across configurations). It explicitly notes that the recommendations may evolve as evaluation science matures.

[Source](https://www.anthropic.com/research/building-strong-safety-evaluations)
