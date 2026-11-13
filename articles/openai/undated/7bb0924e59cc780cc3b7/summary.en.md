---
article_id: 7bb0924e59cc780cc3b7
source_content_hash: 06ec47aa79e56ca81e7f16e16eb721e0786fac8e1ff63cc704269dbf56d12c32
source_summary_hash: 0b940994dc0fd01d05e47cefb08a09f6cc65c8eb55471c1a8bef68fb4c5dc646
generated_at: '2026-11-13T15:53:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Each question includes a scoring rubric with multiple independent and
  objectively assessable items,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: ad38a290b2d69441211a54bd39927df9784e5226874445578c29a3369eba4846
---

# FrontierScience: Two Tracks for Evaluating Expert-Level Scientific Reasoning

FrontierScience covers physics, chemistry, and biology through competition-style short-answer questions and PhD-level research subproblems: 42 international competition medalists or national team coaches and 45 research experts contributed questions, with independent peer review and re-review selecting a public gold-standard set of 100 competition questions and 60 research questions, equally divided across the three disciplines, from pools exceeding 500 and 200 questions, respectively. Evaluation disables browsing and uses GPT-5 at high reasoning effort to judge answer equivalence or apply 10-point research rubrics, requiring at least 7 points for research success and averaging competition and research results over 20 and 30 independent trials; most reasoning models used high effort, while GPT-5.2 used xhigh and officially scored 77% and 25%, compared with Gemini 3 Pro's 76% on competition questions and GPT-5's 25% on research questions. The results show a substantial gap between constrained scientific problem-solving and more open-ended research subproblems, with errors in reasoning, specialized concepts, calculations, and factual accuracy, but the text-only benchmark does not assess wet-lab experiments, actual research outputs, or the ability to propose new directions, and establishes no human performance baseline.

## Practical use

The benchmark supports comparisons of scientific short-answer and research-subproblem performance, while itemized scoring helps locate intermediate reasoning errors. Expert question writing, cross-review, and the retention of undisclosed questions also offer a reference for designing domain-specific evaluations.

## Evidence and limitations

The research track relies on experimental rubrics and a model judge: 25% is the success rate at the 7-point threshold, not an average score or a real-world research completion rate. Excluding questions that internal models answered easily may introduce selection bias, reasoning effort differs across models, and human baselines and validation in multimodal or experimental environments are absent.

[Source](https://cdn.openai.com/pdf/2fcd284c-b468-4c21-8ee0-7a783933efcc/frontierscience-paper.pdf)
