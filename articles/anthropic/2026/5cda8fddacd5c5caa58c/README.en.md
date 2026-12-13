# Finding bugs across the Python ecosystem with Claude and property-based testing

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-14

The post describes a Claude Code-based agent that infers general properties code should satisfy by reading type annotations, docstrings, function names, and comments, then writes Hypothesis property tests to find bugs. Running on 100+ popular PyPI packages, a manual spot-check of 50 of 984 reports found 56% to be valid bugs and 32% worth reporting; when ranked by a 15-point severity score, 86% of the top-scored reports were valid and 81% reportable. Multiple bugs were reported to libraries such as NumPy, aws-lambda-powertools, and tokenizers, with some patches already merged.

## Practical use

Useful for learning how to have LLMs automatically generate property tests to find logic bugs in open-source libraries; the five-step agent workflow (read code, propose properties, write tests, self-reflect, produce reports) and the false-positive triage method can be applied directly to your own testing toolchain.

## Evidence and limitations

The 56%/32%/86% figures come from small-scale manual spot-checks, not full validation of all reports. A python-dateutil case shows the agent can misjudge properties for semantically subtle code; the authors note the work targets general bugs rather than security vulnerabilities, and automated patch generation is future work.

[Source](https://www.anthropic.com/research/property-based-testing)
