---
article_id: 6c5ade233b3666fde04b
source_content_hash: 33cbbe39a9a31f655a91f42e2abba89431a91d11cb895034518b42bb2ed92f48
source_summary_hash: 0bb8690a50cc97468e1494999a5c57ee8ff15f91eb3473de3ccf16d6e556def9
generated_at: '2026-12-13T12:41:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: BioMysteryBench consists of 99 questions from various fields of bioinformatics,
  written by domain experts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:22+00:00'
  input_hash: 113cdc64466cce1e451a2f7bc7476b6bc2a2271add22a251d9534756919eedc5
---

# Evaluating Claude's bioinformatics research capabilities with BioMysteryBench

Anthropic introduced BioMysteryBench, a set of 99 bioinformatics questions written by domain experts based on real sequencing and other data, with objective ground-truth answers derived from controllable data properties or orthogonally validated metadata. Claude answered using standard bioinformatics tools, databases, and analysis code in a container; 76 questions had human expert solutions as a baseline and 23 were difficult questions experts failed to solve. Results show rapid capability gains across Claude generations, with the latest model reliably solving most human-solvable questions and Claude Mythos Preview reaching a 30% solve rate on expert-difficult questions, outperforming a panel of five experts on some tasks; model strategies included leveraging internal knowledge and cross-validating with multiple methods under uncertainty.

## Practical use

The benchmark's design—method-agnostic, objective answers, and allowance for superhuman questions—offers a reference for evaluating AI scientific capability; the BioMysteryBench-preview dataset is available on Hugging Face, and the multi-method convergence strategy can inform analysis workflows.

## Evidence and limitations

Results are Anthropic's self-reported benchmark evaluation covering only bioinformatics analysis tasks, not wet-lab validation or clinical outcomes; unsolved expert-difficult questions may simply be unsolvable. CompBioBench results from Genentech and Roche are likewise company-reported, with figures as stated in the original text.

[Source](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
