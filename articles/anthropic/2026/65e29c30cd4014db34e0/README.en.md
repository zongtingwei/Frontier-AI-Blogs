# How Warp builds self-improving agents on Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-26

The post describes how Warp addresses feedback loss after agent sessions end, using a self-improvement loop built on Agent Skills. The pattern consists of an inner base skill carrying domain knowledge, an outer improver skill that runs on a schedule, and human feedback in between; the improver consolidates accumulated feedback into minimal file edits to the base skill, merged via normal PR review and inherited by later runs. Warp has applied this pattern to agents for spec writing, code review, and issue triage in open-source repos, and shares practices such as writing principles rather than rules, explaining rationale, lowering the friction of giving feedback, and keeping skills small.

## Practical use

Gives developers a directly reusable architecture—two-layer skills plus a human-review loop—for letting agents continuously absorb team feedback. It also offers concrete decision guidance on distinguishing skills from memory, reusing the improver loop, filtering bad feedback, and using verification harnesses in verifiable domains, with an open-source issue-triage example repo to reference.

## Evidence and limitations

The content is Warp's own account of its experience on Claude Platform and an official blog post; effect data (e.g., feedback volume, review scale) is company-reported and not independently evaluated, and no quantified comparisons of improvement outcomes are provided. Results will vary by task domain, feedback quality, and review process, and linked docs and example repos are subject to official availability.

[Source](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)
