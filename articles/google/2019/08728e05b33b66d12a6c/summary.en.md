---
article_id: 08728e05b33b66d12a6c
source_content_hash: f8ea03afe1e0a660c5a30b1b977d99eb95160086bf83d3f7e849f92558caa26e
source_summary_hash: 584513180251ff6e66e08f2df1d50ae4e362a5959a9a6f0c06df76d9935b703b
generated_at: '2026-11-16T11:05:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: still outperformed human participants, with strong humans only winning
  21% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:54+00:00'
  input_hash: 273936d816f29c4f629b3545cddd1e3ffab36823ca63f3e3c182d515154957a9
---

# Capture the Flag: the emergence of complex cooperative agents

The blog reports research published in Science on multi-agent reinforcement learning: the For The Win (FTW) agents achieved human-level performance in Quake III Arena Capture the Flag. The method uses a population of agents, each learning its own internal reward via a two-tier optimisation process, and operating at fast and slow timescales; agents learn only from pixel observations and a single win/loss signal per match, with map layouts changing between matches. In a tournament with 40 human players, FTW exceeded human win-rates and was rated more collaborative; even with a 267 ms observation delay (comparable to human reaction times), strong human players won only 21% of games. Unsupervised analysis found emergent human-like behaviours such as teammate following and opponent-base camping, plus neurons directly coding for specific game states. The blog also reports extending the methods to the full game of Quake III Arena, and notes these ideas later formed a foundation of the AlphaStar agent.

## Practical use

Demonstrates concrete design and results of population-based multi-agent RL, internal reward learning, and two-timescale architectures, useful for studying cooperative-competitive learning in complex environments and for analysing emergent agent behaviours (e.g., neural activation clustering).

## Evidence and limitations

Results are limited to Quake III Arena CTF and its variants plus the team's self-reported extensions; human win-rate data come from a specific 40-player tournament setup; the full-game extension is an initial result as reported at the time, without detailed evaluation.

[Source](https://deepmind.google/blog/capture-the-flag-the-emergence-of-complex-cooperative-agents)
