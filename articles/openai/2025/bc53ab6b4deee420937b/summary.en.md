---
article_id: bc53ab6b4deee420937b
source_content_hash: e881f55807fdc430eab0d5786aa14eff1a2a96ad13710260a5488ea5b3830117
source_summary_hash: 7a5a9e51e60a592045a98e09047cd8349d509aaae66894748e93816af1dcc163
generated_at: '2026-11-13T10:49:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The resulting dataset includes 30 fully reviewed tasks per occupation
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 558fe6f8ea11897a69f5ff4aceb892cf3745edec4aa429b356fb05271cf303df
---

# Measuring the performance of our models on real-world tasks

OpenAI introduces GDPval, built from 44 occupations across nine US industries to create 1,320 knowledge-work tasks, with 220 released openly, spanning deliverables like documents, slides, and spreadsheets. Peer experts blind-review model outputs against human work; the company reports Claude Opus 4.1 performed best among models tested, matching or exceeding human deliverable quality on nearly half of tasks, while GPT-5 stood out on accuracy. The article also releases an experimental automated grading service and explores how model scale, reasoning effort, and task context affect results.

## Practical use

Offers a workplace evaluation closer to real deliverables than exam-style questions, useful for model selection and output acceptance in professional settings, plus a process reference for expert blind review and task vetting.

## Evidence and limitations

Evaluations use one-shot deliverables and do not cover requirement clarification, multi-round revisions, or full job responsibilities. The claimed roughly 100x speed and cost advantage counts only model inference and API costs, excluding human oversight, iteration, and integration, and automated grading remains less reliable than experts.

[Source](https://openai.com/index/gdpval)
