---
article_id: 59625489af3f52287475
source_content_hash: e432d44c9d7adc4752d683ac9229d696af47f565d0b7d32d2e7221872c97dbed
source_summary_hash: 1fa11cac7595c639b10e0c0acbadd9b353e1ed49b3ae8c6e577980a444550ad8
generated_at: '2026-11-16T11:12:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: MuZero models three elements of the environment that are critical to
  planning
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:02+00:00'
  input_hash: 1525bde5f06b17df00358e62508fe3f8f9fb3f3d3de220c3185787f8b911f84b
---

# MuZero learns models and plans in four game domains without rules

MuZero learns only value, policy, and reward with deep networks and combines them with lookahead tree search, without being given the rules. It reportedly surpassed prior algorithms on Atari and matched AlphaZero's superhuman performance in Go, chess, and shogi. MuZero Reanalyze reused its model for replanning 90% of the time; Go strength rose by more than 1,000 Elo when thinking time increased from 0.1 to 50 seconds per move, while Ms Pac-Man experiments linked more planning simulations to faster learning and better final performance.

## Practical use

It offers a concrete architecture for learned planning under unknown dynamics and a basis for experiments on value-policy-reward modeling, tree search, planning budgets, and model reuse.

## Evidence and limitations

Results are confined to game benchmarks and specified training settings. Robotics and industrial uses are future possibilities without real-world validation here, and gains in Elo and performance require additional computation and simulations.

[Source](https://deepmind.google/blog/muzero-mastering-go-chess-shogi-and-atari-without-rules)
