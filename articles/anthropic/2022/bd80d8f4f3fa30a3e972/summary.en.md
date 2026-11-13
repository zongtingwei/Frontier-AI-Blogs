---
article_id: bd80d8f4f3fa30a3e972
source_content_hash: e9bdad398f9f3324d9e0647f900603396b193928bc5b6ba5dacb9200dbe6d7d2
source_summary_hash: 53f0a422160aa4490752f4441eaa74164be6e68ae77bfa8525d54da13d6d3f91
generated_at: '2026-11-13T15:45:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: results are encouraging, with model-assisted humans outperforming machines
  by about 10 percentage points
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 074eb806cc8248aeb352d4a835c43fa2a47bddbb00ed730293f98086524c56e8
---

# An Experimental Framework for Scalable Oversight of Large Language Models and Human–AI Evaluation

The report proposes a 'sandwiching' framework for scalable oversight: select tasks where model ability falls between that of ordinary participants and experts, let nonexperts supervise with model assistance, and have experts evaluate the results; its proof of concept uses a 52-billion-parameter RLHF-fine-tuned dialogue assistant on MMLU specialist questions and QuALITY long-document reading under a five-minute limit, allowing only conversational interaction and substituting existing answer labels for expert evaluation. Each task ultimately included four participants, with each human condition evaluated on 100 validation questions; mean individual model-assisted accuracy reached 75.4% and 76.8%, respectively, versus 57.2% and 48.6% without assistance and 65.6% and 66.9% for the best automated baselines, rising to 78% and 86% after confidence-weighted aggregation. Participants benefited from checking source passages, breaking down questions, and comparing model responses, but accuracy gains did not ensure better confidence calibration, and MMLU human–model teams still made highly confident errors; answers were also revealed after each question and two participants with strong unassisted performance were excluded, so the results support the framework's feasibility without establishing that conversational oversight can reliably constrain more capable future systems.

## Practical use

The study provides an implementable framework for comparing the accuracy and confidence calibration of humans, models, and human–model teams in scalable oversight research. It also supplies a baseline for studying oversight approaches such as debate and self-critique.

## Evidence and limitations

The experiments cover only two types of multiple-choice tasks and small participant samples, with different evaluation sample coverage for human and automated baselines; answer feedback, participant selection, and the fixed model setup limit generalization. Expert performance came from prior results or estimates rather than direct measurement in this experiment, and subsequent fine-tuning or high-stakes real-world deployment was not evaluated.

[Source](https://arxiv.org/pdf/2211.03540)
