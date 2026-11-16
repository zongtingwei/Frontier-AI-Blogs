# AI for the Board Game Diplomacy

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-06

This DeepMind blog introduces research published in Nature Communications using the seven-player negotiation board game Diplomacy as a sandbox for studying AI agent communication and cooperation. The team augmented non-communicating agents with contract negotiation protocols (Mutual Proposal Protocol and Propose-Choose Protocol), using the Nash Bargaining Solution and Monte-Carlo simulations to find mutually beneficial deals, letting negotiating agents significantly outperform non-communicating baselines. The study found that Simple and Conditional Deviators significantly outperform honest Baseline Negotiators; introducing Binary and Sanctioning Defensive Agents reduced the advantage of deviation, with Sanctioning Agents driving a Learned Deviator to honor more than 99.7% of its contracts.

## Practical use

Demonstrates experimental designs for studying agent cooperation, trust, and commitment-keeping in game sandboxes; a methodological reference for multi-agent negotiation mechanisms and preventing contract violation.

## Evidence and limitations

Conclusions are based on simulated experiments in the Diplomacy game environment and are of reference value only; they cannot be equated to real-world human collaboration or deployed AI systems. The blog also notes cooperation can gradually erode when sanctioning is costly, potentially requiring trust and reputation systems.

[Source](https://deepmind.google/blog/ai-for-the-board-game-diplomacy)
