# Quantifying Infrastructure Noise in Agentic Coding Evals: How Resource Configuration Affects Terminal-Bench Scores

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-05

Anthropic ran the same Claude model and harness on Terminal-Bench 2.0 under six resource configurations, from strict adherence to task specs to no upper limits, and found success rates rise with resource headroom: moving from 1x strict execution to no limit raised the overall score by 6 percentage points (p<0.01) and cut infrastructure error rates from 5.8% to 0.5%. Up to about 3x extra resources mainly eliminates infrastructure errors like OOMs, while beyond 3x it starts genuinely helping agents solve tasks they otherwise couldn't, changing what the eval actually measures. A cross-experiment on SWE-bench showed the effect in the same direction but smaller (only 1.54 percentage points higher at 5x).

## Practical use

Helps eval developers and leaderboard users understand that container resource configuration and execution method are overlooked experimental variables, and leaderboard gaps within 2-3 percentage points may stem from infrastructure rather than model capability. The blog recommends specifying per-task resource guarantees and hard caps, and empirically calibrating them so the spread between lower and upper bounds falls within noise.

## Evidence and limitations

Experiments were mainly on Anthropic's own models and its Google Kubernetes Engine cluster; observations on non-Claude models were preliminary and not rigorously tested. Effects of timing and time of day on pass rates were anecdotal and unquantified, and suggested coefficients (like 3x) vary by benchmark and task distribution, so they are only indicative.

[Source](https://www.anthropic.com/research/infrastructure-noise)
