---
article_id: f763b4c62e0351e6b249
source_content_hash: a4963b3b179eeadb6c2c4a0f9b72b5986413f4e036a0888cc82acb5af3ff5280
source_summary_hash: 7330d479b15b580eebb26ed9527093f6881034da6a7fa2f450945751e02cbc05
generated_at: '2026-11-16T11:07:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: sanctioning peers who break contracts dramatically reduces the advantages
  they can gain by abandoning their commitments
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:05+00:00'
  input_hash: 854ae71fd3ed9c05a998200019bd8cd8ce31a827c81daa7c2edb3274c743414e
---

# AI for the Board Game Diplomacy

This DeepMind blog introduces research published in Nature Communications using the seven-player negotiation board game Diplomacy as a sandbox for studying AI agent communication and cooperation. The team augmented non-communicating agents with contract negotiation protocols (Mutual Proposal Protocol and Propose-Choose Protocol), using the Nash Bargaining Solution and Monte-Carlo simulations to find mutually beneficial deals, letting negotiating agents significantly outperform non-communicating baselines. The study found that Simple and Conditional Deviators significantly outperform honest Baseline Negotiators; introducing Binary and Sanctioning Defensive Agents reduced the advantage of deviation, with Sanctioning Agents driving a Learned Deviator to honor more than 99.7% of its contracts.

## Practical use

Demonstrates experimental designs for studying agent cooperation, trust, and commitment-keeping in game sandboxes; a methodological reference for multi-agent negotiation mechanisms and preventing contract violation.

## Evidence and limitations

Conclusions are based on simulated experiments in the Diplomacy game environment and are of reference value only; they cannot be equated to real-world human collaboration or deployed AI systems. The blog also notes cooperation can gradually erode when sanctioning is costly, potentially requiring trust and reputation systems.

[Source](https://deepmind.google/blog/ai-for-the-board-game-diplomacy)
