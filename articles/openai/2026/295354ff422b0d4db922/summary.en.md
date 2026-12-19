---
article_id: 295354ff422b0d4db922
source_content_hash: da96d26cec81946ab45b544b9eb8d2f9908c7f887cb95132de48d72244999721
source_summary_hash: bfbe7e4b7d1c184fcc524debf907df1663109e42419a137d7890498263a6230a
generated_at: '2026-12-19T06:34:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Images 2.6 generates images 50% faster than before
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:05+00:00'
  input_hash: c23f92937219775302e1fe3fbb25f319d42550064bf650c394dc0036677c28d0
---

# Introducing Images 2.6

The blog announces Images 2.6, now available in ChatGPT, Codex, and the API. It can generate GIF animations (e.g., brand mascots, memes, animated storyboards) and animate characters from simple sketches, with generation speed improved by 50%. The API offers two models—Flare (fastest, 6 seconds at low quality) and Sunburst (better detail and consistency at medium-to-high quality)—plus marker-based image editing, SVG export, and a complexity parameter; for most edits, low complexity paired with the desired quality level is recommended.

## Practical use

Helps users choose between models: use Flare for fast output, Sunburst for high detail and cross-edit consistency; developers can tune the complexity parameter and use image markers and SVG export. Two complete GIF prompt examples can be directly reused to generate looping animated sprites.

## Evidence and limitations

Speed, quality, and consistency figures are company-reported with no third-party benchmarks; safety evaluation details are in a separate system card and not covered here. Early customer examples (e.g., Town) are single-case showcases.

[Source](https://openai.com/index/introducing-images-2-6)
