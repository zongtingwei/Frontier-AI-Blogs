---
article_id: 7e4bda609cfe4368df86
source_content_hash: e14e91cb4f905fb2f07702f67708dc1e33bae5fb0d054034892d04a5d09d076a
source_summary_hash: ba62f2a4f7409964eb73c5fb1817d6bca784a2fa716a37547898e6276902c16e
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it can still be confused in situations very different from what it’s
  seen.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: 1c91bfc8aaaaba84d289a707c15508c9312ef76796aba254e246bd690d2b8fa7
---

# More on Dota 2

The article reviews how the Dota 2 1v1 bot progressed via self-play and system improvements from barely competing with skilled players to beating top professionals in about a month. The bot observed and acted through the game API, used win/loss and basic metric rewards, and relied on an item-build whitelist, a separately trained opening creep-blocking policy, and some manual adjustments. The article also discloses several exploitative strategies players found, plus cloud engineering details and replay data collected for later research.

## Practical use

It provides a real-world case of a competitive self-play system spanning interfaces, rewards, and training operations, and reveals the gap between top-tier match results and out-of-distribution robustness.

## Evidence and limitations

The results apply to standard 1v1 rules and do not mean the full 5v5 game is solved; the system involved manual constraints and patches, and core algorithmic details were not disclosed at the time.

[Source](https://openai.com/index/more-on-dota-2)
