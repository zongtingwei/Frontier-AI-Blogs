---
article_id: 1423c176d4b3c9285ffa
source_content_hash: dfd9b5f0f825c4473ef23917a8f0de8e9826a30383fc5bd968d622f8552a097a
source_summary_hash: e1d1d722084527ebcd7c405b73c7090120a572157124eab5bd540b5965dbb503
generated_at: '2026-12-13T12:41:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the gap between the most- and least-resourced setups on Terminal-Bench
  2.0 was 6 percentage points
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:24+00:00'
  input_hash: 2333d1b46c4cf76b32533d478a1992bdbebc028139537e1dead28939675a8692
---

# Quantifying Infrastructure Noise in Agentic Coding Evals: How Resource Configuration Affects Terminal-Bench Scores

Anthropic ran the same Claude model and harness on Terminal-Bench 2.0 under six resource configurations, from strict adherence to task specs to no upper limits, and found success rates rise with resource headroom: moving from 1x strict execution to no limit raised the overall score by 6 percentage points (p<0.01) and cut infrastructure error rates from 5.8% to 0.5%. Up to about 3x extra resources mainly eliminates infrastructure errors like OOMs, while beyond 3x it starts genuinely helping agents solve tasks they otherwise couldn't, changing what the eval actually measures. A cross-experiment on SWE-bench showed the effect in the same direction but smaller (only 1.54 percentage points higher at 5x).

## Practical use

Helps eval developers and leaderboard users understand that container resource configuration and execution method are overlooked experimental variables, and leaderboard gaps within 2-3 percentage points may stem from infrastructure rather than model capability. The blog recommends specifying per-task resource guarantees and hard caps, and empirically calibrating them so the spread between lower and upper bounds falls within noise.

## Evidence and limitations

Experiments were mainly on Anthropic's own models and its Google Kubernetes Engine cluster; observations on non-Claude models were preliminary and not rigorously tested. Effects of timing and time of day on pass rates were anecdotal and unquantified, and suggested coefficients (like 3x) vary by benchmark and task distribution, so they are only indicative.

[Source](https://www.anthropic.com/research/infrastructure-noise)
