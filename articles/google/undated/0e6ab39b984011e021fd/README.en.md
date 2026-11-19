# SC2LE: DeepMind and Blizzard open StarCraft II as a deep reinforcement learning research environment

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/59ae9aac4ba8a6243e36ca5b86bc6cb5e03d74b910bd40cf1b3cc38d97e9ddf9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The technical report introduces SC2LE (StarCraft II Learning Environment), released jointly by DeepMind and Blizzard, comprising a Linux StarCraft II binary, a game API, and the open-source Python interface PySC2. Observations use screen and minimap feature layers (64x64 in experiments) plus non-spatial features; the action space mimics the human point-and-click interface with ~300 action functions and 13 argument types (about 10^8 combinations), and agents act every 8 game frames (~180 APM). The environment includes 7 mini-games (e.g., MoveToBeacon, CollectMineralShards, BuildMarines) and ~800,000 human replays from BattleNet ladder. A3C baselines with Atari-net, FullyConv, and FullyConv LSTM architectures reached near-novice human level on mini-games—beating some DeepMind internal testers but far below GrandMaster players—and on full 1v1 games (Terran vs Terran, Abyssal Reef LE map) failed to beat even the simplest built-in AI with either win-loss or Blizzard score rewards. Supervised learning on the 800k replays with a dual-head network gave FullyConv 64% win-loss prediction accuracy (65% after 15 minutes), ~37.8-37.9% top-1 action prediction accuracy, with arFullyConv better at screen coordinate prediction (10.5% vs 9.5%); the imitation-learned policy beat the report's RL baseline on the constrained BuildMarines mini-game.

## Practical use

Details of SC2LE's observation, action, and reward design, plus concrete performance and failure modes of deep RL baselines at the time; guidance on feature-layer resolution, APM settings, reward structure (win-loss/Blizzard score), and mini-game definitions useful for building complex RL environments or hybrid imitation-RL pipelines.

## Evidence and limitations

Results reflect 2017 baselines (A3C) and simplified settings: preprocessed feature layers rather than RGB pixels, abstracted actions, turn-based lock-step rather than real-time play, and full games limited to playing the built-in AI, with future versions possibly relaxing these simplifications. Human comparisons on mini-games used only two baselines (one novice, one GrandMaster), replays were not elite-filtered (under 1% Masters), and all numbers reflect only conditions at the time, not later systems such as AlphaStar.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/deepMind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment/sc2le.pdf)
