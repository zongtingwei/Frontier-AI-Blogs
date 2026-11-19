---
article_id: 0e6ab39b984011e021fd
source_content_hash: 0c8717793d67dbe22f1eae54c09d36bdd67334e68a3519aed9b2ab37b9453b21
source_summary_hash: 004b2ebf5b55b968fbe3470dc70c2ce764f2c302f0df5b4f913899356f494bee
generated_at: '2026-11-19T05:33:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'StarCraft II: A New Challenge for'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:16+00:00'
  input_hash: c9a805a6fd8806748257a8d6bef857df16e94a7a0b8d99798fe710cfdaf985d4
---

# SC2LE: DeepMind and Blizzard open StarCraft II as a deep reinforcement learning research environment

The technical report introduces SC2LE (StarCraft II Learning Environment), released jointly by DeepMind and Blizzard, comprising a Linux StarCraft II binary, a game API, and the open-source Python interface PySC2. Observations use screen and minimap feature layers (64x64 in experiments) plus non-spatial features; the action space mimics the human point-and-click interface with ~300 action functions and 13 argument types (about 10^8 combinations), and agents act every 8 game frames (~180 APM). The environment includes 7 mini-games (e.g., MoveToBeacon, CollectMineralShards, BuildMarines) and ~800,000 human replays from BattleNet ladder. A3C baselines with Atari-net, FullyConv, and FullyConv LSTM architectures reached near-novice human level on mini-games—beating some DeepMind internal testers but far below GrandMaster players—and on full 1v1 games (Terran vs Terran, Abyssal Reef LE map) failed to beat even the simplest built-in AI with either win-loss or Blizzard score rewards. Supervised learning on the 800k replays with a dual-head network gave FullyConv 64% win-loss prediction accuracy (65% after 15 minutes), ~37.8-37.9% top-1 action prediction accuracy, with arFullyConv better at screen coordinate prediction (10.5% vs 9.5%); the imitation-learned policy beat the report's RL baseline on the constrained BuildMarines mini-game.

## Practical use

Details of SC2LE's observation, action, and reward design, plus concrete performance and failure modes of deep RL baselines at the time; guidance on feature-layer resolution, APM settings, reward structure (win-loss/Blizzard score), and mini-game definitions useful for building complex RL environments or hybrid imitation-RL pipelines.

## Evidence and limitations

Results reflect 2017 baselines (A3C) and simplified settings: preprocessed feature layers rather than RGB pixels, abstracted actions, turn-based lock-step rather than real-time play, and full games limited to playing the built-in AI, with future versions possibly relaxing these simplifications. Human comparisons on mini-games used only two baselines (one novice, one GrandMaster), replays were not elite-filtered (under 1% Masters), and all numbers reflect only conditions at the time, not later systems such as AlphaStar.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/deepMind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment/sc2le.pdf)
