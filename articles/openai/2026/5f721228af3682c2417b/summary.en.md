---
article_id: 5f721228af3682c2417b
source_content_hash: 59682842d78392e0701d19e4a7f5f201ebc2cefd59fb630069a6a5471116285d
source_summary_hash: cf18bbce75a0c842666cdc8aa79cb69a577872cbe508ba1f5d20b971d297ef76
generated_at: '2026-11-13T10:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ''
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 49b62f768d0d2a3f61263a152b313174c67392095903349539dbd10f5c6033bd
---

# Measuring how AI agents handle everyday wet-lab science

OpenAI and Ligo released BioBasicsBench, which uses 100 real experimental tasks to evaluate how well models interpret gels, microscopy images, sequencing files, and experimental controls. The article reports that GPT-6 Astra at the xhigh setting earned an average of 66.7% of available points; this is an average score computed under the grading rules, not an experimental success rate.

## Practical use

Its design, which includes spotting incorrect controls and acknowledging insufficient evidence, can serve as a reference for building reliability tests for biology research assistants.

## Evidence and limitations

The benchmark uses experiment-generated data but tests models' data interpretation, and the authors show failures such as wrong colony selection, counting bias, and ignoring contradictory evidence. This does not establish that models can independently make reliable experimental judgments.

[Source](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science)
