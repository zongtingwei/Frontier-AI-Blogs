---
article_id: 6c478793ad50e2d4bb92
source_content_hash: b484c7e5e3d06069fe11002d54e941b412b317d521947d761e30c776c6d3c9ea
source_summary_hash: e91c8efbcab14b8679ce4d81fbedfbd23f0d360b12d4ba235819b6559033c67e
generated_at: '2026-11-13T10:50:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the assisted group finds 50% more flaws than the control group.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 57a1e6a8ee2a987ad68074a56fb9af1bd31b7e233620b38857bb17683463e484
---

# AI-written critiques help humans notice flaws

The study trains models via supervised learning to critique topic-based summaries and shows reviewers eight model critiques per summary. Assisted reviewers found 50% more flaws in model summaries than controls, and the detection rate of designated flaws in deliberately misleading summaries rose from 27% to 45%; larger models are better at self-critique and can improve outputs accordingly, but the gap between recognizing a flawed answer and writing a specific, understandable critique did not clearly narrow with scale.

## Practical use

Provides experimental evidence for adding AI critiques to human review processes and suggests separately measuring error detection and the ability to explain errors.

## Evidence and limitations

Experiments were limited to topic summaries assessable in about 10 minutes by humans, with harder-to-supervise tasks untested; flaws were still missed after assistance, and scaling did not eliminate the detection-versus-explanation gap.

[Source](https://openai.com/index/critiques)
