---
article_id: 04eef9e16814da8ae09c
source_content_hash: 7738016ce1a1ca883129e927fdf04cd3a70cad149056f793c7d2b7337cfdb470
source_summary_hash: da7ffcf2e93a0721bb1edfa240f324fbf481a162d993d90c053b16503e821cae
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A further “judge” model then scores the resulting transcripts for misaligned
  behaviors.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: f978c1cee57e3724083557078fd6185648e4db1f7f92194c7652906f209d32cb
---

# Donating our open-source alignment tool

Petri 3.0 updates the open-source alignment testing tool and transfers its development to the non-profit AI evaluation organization Meridian Labs, aimed at increasing the tool's independence and the credibility of its results. Petri uses an auditor model to simulate scenarios and a judge model to score the target model's misaligned behavior; the new version splits auditor and target components, uses Dish with real system prompts and runtime harnesses to improve test realism, and integrates Bloom for in-depth evaluation of specific behaviors. Per Anthropic, Petri has been used for alignment evaluations of every Claude generation since Claude Sonnet 4.5.

## Practical use

Offers a reference for teams building model-behavior audit pipelines, especially combining broad scenario screening with targeted testing for behaviors like deception and sycophancy.

## Evidence and limitations

The article provides no accuracy or false-positive comparisons for the new version. Improved scenario realism does not guarantee models won't recognize tests, and automated model scoring is not equivalent to safety assurance in real deployments.

[Source](https://www.anthropic.com/research/donating-open-source-petri)
