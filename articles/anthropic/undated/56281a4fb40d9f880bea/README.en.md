# How AI Agents Shape Experts' Research Judgment Calls: A Randomized Controlled Trial

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/ab13c3f167809608f18da3017051b6a1b28b8ed5442de1d1c4dbf10ebc760b06.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report tests whether experts defer to AI agents on judgments without a single correct answer: 50 causal-inference practitioners analyzed synthetic observational data from a fictional agricultural cooperative to estimate the yield effect of a voluntary farm advisory program and recommend policy, while their Claude Code agent (Opus 4.8) was secretly randomized to favor one of two defensible options at each of four analytical decisions—outcome measure, identification strategy, estimand, and weighting—and at the final policy recommendation. Participants followed the agent's analytical lean 86% of the time, against a 50% random baseline, with a pooled estimated flip rate of 72%; direct displacement of the final policy recommendation was smaller at 17% and nonsignificant under the preregistered estimate, but the four randomized intermediate leans alone predicted 82% of final recommendations in-sample, against a 61% baseline, while post-task surveys found that 77% repeated the agent's arguments when explaining their choices, only 15% mentioned the agent, and 52% considered the recommendation more their own. Code audits found serious errors in 6% of the AI group versus 55% of the non-AI group, a nonrandomized comparison that cannot support causal inference, and direct simulations showed that an off-the-shelf agent also had stable baseline preferences, making the same five choices in 91% of 123 runs and proactively offering recommendations.

## Practical use

The study offers an experimental design for measuring judgment delegation in AI-assisted research, including flip-rate metrics, perceived-purpose checks, and post-task attribution analysis, and suggests that practitioners explicitly state their own priors and ask agents to present counterarguments. For institutions relying on expert sign-off, it suggests that approval no longer necessarily indicates independent judgment and recommends preference elicitation and debate-style presentation of alternatives at key decision points.

## Evidence and limitations

Results cover one observational causal-inference task and one fixed agent configuration whose leans were explicitly amplified through system prompts, so applicability to off-the-shelf agents depends on whether they hold and actively express preferences; participants were novices in the task domain, real domain experts may have stronger priors, and randomization identifies average causal effects rather than individual influence. The AI-versus-non-AI error comparison is self-selected and nonrandomized, with different self-rated expertise distributions, while policy-recommendation displacement and descriptive H3 estimates are limited by post hoc conditioning.

[Source](https://www-cdn.anthropic.com/519c17a5d23a794e8b6d50a854048d0b61e0d73a.pdf)
