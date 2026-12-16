---
article_id: 2c827cba158d2f26e6e9
source_content_hash: 2222ce73b9f5fb6508c747994889b926967a4317ff30ad1d3c4f45472b777d92
source_summary_hash: c2782b0556468008362297b027a196ce1fbf1ed4b10ef585cddb06a838eeda5f
generated_at: '2026-12-16T03:47:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The solution is a vortex, a spinning swirl of fluid, that spirals inward
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:12+00:00'
  input_hash: cc7db1f3cd4b8cc5f3d28cb88fae1fe2ace99213ac0aa4a8e39f2b47e61d57d3
---

# On the Navier–Stokes Millennium Prize Problem

The blog reports OpenAI's claim that its internal multi-agent system (about 10,000 concurrent agents, 2.7 million messages) produced, in roughly 88 hours, an analytic proof for the Navier–Stokes existence and smoothness problem, arguing that 3D incompressible fluid can develop a finite-time singularity from a smooth state at rest; the solution is a vortex, a spinning swirl of fluid that spirals inward with energy remaining finite. It says a smaller run (about 100 agents, ~50 hours) first solved the regularity problem for the unforced Euler equations. The proof was reportedly formalized and verified in Lean by GPT-6 Astra in about 17 hours; OpenAI states it will not seek the Millennium Prize and says its work is independent of Anthropic's concurrent work by Alpöge and Buckmaster on a forced Euler version.

## Practical use

Provides the official account of the proof idea (inward-spiraling stretched vortex solutions with bounded energy), the scale of the multi-agent solving pipeline, and the Lean verification approach—useful as a case study in AI-assisted mathematical research.

## Evidence and limitations

All results are self-reported by OpenAI; neither the proof nor the Lean formalization has been independently peer-reviewed. Claims about internal model capabilities come from official reports and cannot be used to infer the real performance of future public models.

[Source](https://openai.com/index/navier-stokes-solution)
