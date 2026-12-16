---
article_id: 0bd92d5ec1998d78363c
source_content_hash: 896bc17b626e9bb66a054c7bd77b8f619b5b914c5e58b73c32d23eda5dbd9a09
source_summary_hash: 913564a6eb251d9b9b632c3790834b248f19868ef66a1fc4ede7e18750dffd70
generated_at: '2026-12-16T03:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a team of 100 agents matched the predicted antibody design quality
  of a team of 10 in about half the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:21+00:00'
  input_hash: ed6a25ea7e25638ebd3a9a1a716718e883e35fe2b0e67894155e14c3d79a65af
---

# Evidence from scaling agents at Anthropic

Anthropic's blog reports on internal agent-team usage: in October 2026 about 43,000 agents ran concurrently on its internal platform, roughly 8x the employee count, with ~72% of agents collaborating in teams of 10 or more. It introduces a 'team scaling factor' measuring speedup from team size: across 14 internal benchmarks the factor ranged from 0.38 to 0.91, and a 100-agent team reached a 95% target score about 10x faster than a 10-agent team while using only ~14% more output tokens. Early tests also showed a 100-agent team matching a 10-agent team's predicted antibody-design scores in about half the time, and agents controlling physical devices like microscopes could speed up observations.

## Practical use

Provides quantitative evidence on large-scale multi-agent collaboration in enterprise R&D and the definition and measurement of the team scaling factor (fitting T(N)=W/N^λ), useful for judging whether one's own tasks suit larger agent teams; the failure cases around excessive approvals and coordination overhead directly inform multi-agent system design.

## Evidence and limitations

The data are Anthropic's self-reported internal statistics and controlled test results; task-time estimates came from Claude models and are estimates rather than objective measurements. The antibody-design scores come from structure-prediction models without wet-lab validation, the causal link between agent workload and R&D speedup is hard to isolate from real-world data, and the science-domain findings are only early small-scale tests.

[Source](https://www.anthropic.com/institute/scaling-agents)
