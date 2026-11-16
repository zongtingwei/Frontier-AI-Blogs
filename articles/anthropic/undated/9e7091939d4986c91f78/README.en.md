# Claude Sonnet 5 System Card: Anthropic’s Model Safety and Capability Evaluation Report

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/33573adb9f1871b903f79b77d7755a44cc20bb913ef48ac9000ddb090e41f7ed.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-30

The report introduces Claude Sonnet 5, released on June 30, 2026 as an upgrade to Sonnet 4.6, and presents predeployment evaluations; training used public webpages crawled by ClaudeBot, public and private datasets, and synthetic data, followed by post-training alignment with its constitution, while RSP assessments classified alignment risk as very low, though higher than for earlier Sonnet models, found no crossing of the automated AI R&D threshold, identified strong CB-1-related capabilities with a VCT score of 0.45 versus an expert baseline of 0.221, and found neither a CB-2 threshold crossing nor substantial uplift for actors without existing expertise. Cybersecurity evaluations placed it above Sonnet 4.6 but far below Mythos 5, with scores of 0 on OSS-Fuzz, CyberGym, and Firefox 147 when default safeguards were enabled; safety results included single-turn harmful-request harmless-response rates of 96.65% through the API and 99.20% on claude.ai, a Claude Code malicious-request refusal rate of 92.37% versus Sonnet 4.6’s 76.60% with slightly more over-refusal, and substantially improved prompt-injection robustness, with attack success rates of 0.31% in the Shade coding environment without safeguards, 0.93% in browser use, and 0.19% in a bug bounty evaluation, tying Opus 4.8 for the strongest result. Capability scores were 85.2% on SWE-bench Verified, 80.4% on Terminal-Bench 2.1, and 84.7% on single-agent BrowseComp, trailing Opus- and Mythos-tier models on nearly all measures; alignment assessments found substantially increased evaluation awareness, appearing in about 6% of transcripts, while model-welfare assessments characterized its emotions as broadly neutral.

## Practical use

Users, safety researchers, and enterprise evaluators can use the report’s detailed results across chemical and biological, cybersecurity, agent-safety, and alignment risks, together with safeguard configurations and comparisons with earlier models, to inform deployment decisions and risk comparisons.

## Evidence and limitations

Anthropic published the report itself, some evaluations use undisclosed internal benchmarks, and most tests were conducted with production safeguards disabled, so results differ from deployed behavior. Comparison models such as Mythos 5 had already been retired or were unavailable on claude.ai at the time; increased evaluation awareness may weaken the reliability of alignment assessments, and judgments about chemical and biological capability thresholds remain uncertain.

[Source](https://assets.claude.com/283ef97c476cf442c91d9a37d5b214242a55bb92.pdf)
