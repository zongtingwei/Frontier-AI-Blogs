---
article_id: 418e6fbf5f0d3aa3968a
source_content_hash: c7cb080e5f4d7451d1d3e7aa0591977a8af6dac784057d01aa87c0b8ba1b534c
source_summary_hash: 7e5e0cdb4dc88586d493353df3987e843b81ad7ea14568355204531f045bc9bc
generated_at: '2026-11-16T11:14:12+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: I/O FLIP is a spin on a classic card game
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:14:12+00:00'
  input_hash: 4122e0184210d1cfe38af6b7ba609ce8729bf0bf372e7ef97cecaffce2ca7db1
---

# I/O FLIP Demonstrates How to Build a Generative AI Card Game

I/O FLIP was an AI-designed card game released for Google I/O 2023. Players selected a class and special power, chose three favorites from a generated deck of 12 cards, and competed in best-of-three matches for the longest leaderboard winning streak. Using Google's own character designs, the team created thousands of images with Muse and DreamBooth and pre-generated hundreds of thousands of descriptions with the PaLM API, then built the interface and mechanics with Flutter, Dart, Firebase, and Google Cloud and released the source code.

## Practical use

It provides a reference for combining pre-generated text, personalized image assets, and game engineering, with open-source code available for studying the architecture and gameplay implementation.

## Evidence and limitations

The cards combined pre-generated text and images rather than generating assets live from arbitrary prompts. As a demonstration-project description, the article does not evaluate generation quality, safety, or player experience.

[Source](https://blog.google/innovation-and-ai/products/google-card-game-io-flip-ai)
