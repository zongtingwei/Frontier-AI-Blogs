---
article_id: 3affd723acef1c911b95
source_content_hash: 30adad26a0276b87de51c03e9994c986d19bdfa8981d3ffa0f60137e22199cc6
source_summary_hash: 7dad82fe427e14ec039a27d6d6754287d338ce69560c12845e40f9b0be3dc5da
generated_at: '2026-11-16T11:12:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: In a series of test matches held on 19 December, AlphaStar decisively
  beat
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:10+00:00'
  input_hash: 5c20847cd2159aae86501f7ac2a3f5bb739da165badc4f8f75f49fd07b137df4
---

# AlphaStar: League-Based Training for StarCraft II

The blog reports that AlphaStar defeated MaNa 5–0 under professional match conditions on December 19, after also defeating TLO 5–0; the system trained directly from raw game data through supervised and reinforcement learning. Its network combined a Transformer, deep LSTM, autoregressive policy head, and pointer network, while league-based multi-agent training explored strategies by branching competitors and adapting objectives; the league ran for 14 days with 16 TPUs per agent and up to 200 years of real-time play per agent. The raw-interface version averaged about 280 APM and a 350-millisecond observation-to-action delay, and the final strategy mixture ran on a single desktop GPU.

## Practical use

It provides a concrete multi-agent league-training example for imperfect information, long sequences, and large action spaces, combining imitation, off-policy actor-critic learning, experience replay, self-imitation, and policy distillation; extensions to weather, language, and safety are research suggestions only.

## Evidence and limitations

Evaluation was restricted to Protoss versus Protoss on CatalystLE in game version 4.6.2 and cannot be generalized to all races or real-world tasks. The match version directly read visible units without camera movement; a camera-interface prototype trained for only seven days lost an exhibition match to MaNa. A full technical paper was still in preparation, and the attribution of superiority primarily reflects the team's analysis.

[Source](https://deepmind.google/blog/alphastar-mastering-the-real-time-strategy-game-starcraft-ii)
