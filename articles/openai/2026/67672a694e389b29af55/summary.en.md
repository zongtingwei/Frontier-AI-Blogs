---
article_id: 67672a694e389b29af55
source_content_hash: b9193044dc27ad83b6ce3d2a53a458dda20f0122641cc6ee7aca812b5afdd7da
source_summary_hash: b9afaf6c18c9f6db54e78ce9c6c1a8fa1f3c0c1f276cb157573f62e860a522ac
generated_at: '2026-11-16T08:44:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Amplitude estimates that Wave can help teams ship product improvements
  in 1–2 days
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:32+00:00'
  input_hash: 01aaaa243b67393c7bdc3cd3dd0ff5d111e9ce99486cbe350f39e271e7be4b13
---

# How Amplitude ships product improvements in 1–2 days with OpenAI

Amplitude's proactive product agent Wave is roughly 80% built on OpenAI models (GPT-6.1 Sol, GPT-6 Luna, and GPT-Image-2.5 Flare), analyzing session replays, data, and code to find improvement opportunities, generate technical plans, then hand off to coding agents like Codex and measure impact. In a homepage case study, Wave noticed users bypassing generic suggestion cards and personalized them based on recent activity, raising card sends 160% versus control within a day. Amplitude reports task-specific evaluations scoring GPT-6.1 Sol 4.06/5 on survey-style benchmarks and estimates release time shrinking from about a month to 1–2 days.

## Practical use

Shows a multi-model agent workflow design (reasoning, low-cost scanning, image mockups) plus the full pipeline from opportunity discovery to coding-agent handoff with A/B validation, useful as a reference for product agent architecture and model selection evaluation.

## Evidence and limitations

Data comes from Amplitude's self-reported internal evaluations and a single homepage case; customer-side statistics are interpolated from milestones and labeled illustrative. Wave was in beta, so results like the 160% lift are not guaranteed to generalize.

[Source](https://openai.com/business/customer-stories/amplitude)
