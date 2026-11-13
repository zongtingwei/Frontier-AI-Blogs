# An Experimental Framework for Scalable Oversight of Large Language Models and Human–AI Evaluation

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/534ef4f8a41b2053736fdf7cdbb40de3a582e5baa176fc3ea6629708451546c6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-11-11

The report proposes a 'sandwiching' framework for scalable oversight: select tasks where model ability falls between that of ordinary participants and experts, let nonexperts supervise with model assistance, and have experts evaluate the results; its proof of concept uses a 52-billion-parameter RLHF-fine-tuned dialogue assistant on MMLU specialist questions and QuALITY long-document reading under a five-minute limit, allowing only conversational interaction and substituting existing answer labels for expert evaluation. Each task ultimately included four participants, with each human condition evaluated on 100 validation questions; mean individual model-assisted accuracy reached 75.4% and 76.8%, respectively, versus 57.2% and 48.6% without assistance and 65.6% and 66.9% for the best automated baselines, rising to 78% and 86% after confidence-weighted aggregation. Participants benefited from checking source passages, breaking down questions, and comparing model responses, but accuracy gains did not ensure better confidence calibration, and MMLU human–model teams still made highly confident errors; answers were also revealed after each question and two participants with strong unassisted performance were excluded, so the results support the framework's feasibility without establishing that conversational oversight can reliably constrain more capable future systems.

## Practical use

The study provides an implementable framework for comparing the accuracy and confidence calibration of humans, models, and human–model teams in scalable oversight research. It also supplies a baseline for studying oversight approaches such as debate and self-critique.

## Evidence and limitations

The experiments cover only two types of multiple-choice tasks and small participant samples, with different evaluation sample coverage for human and automated baselines; answer feedback, participant selection, and the fixed model setup limit generalization. Expert performance came from prior results or estimates rather than direct measurement in this experiment, and subsequent fine-tuning or high-stakes real-world deployment was not evaluated.

[Source](https://arxiv.org/pdf/2211.03540)
