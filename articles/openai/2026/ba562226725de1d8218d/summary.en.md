---
article_id: ba562226725de1d8218d
source_content_hash: 50c4cbd55fbd59b029e3489576a5f7120a884bd65000d9d135835654c09602fd
source_summary_hash: f332a9bbb7e8cc05fad224e23de228379e9d3aa4a34a43fabfe5772b6424de98
generated_at: '2026-12-19T06:34:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑Rosalind out-performs GPT‑5.5 at 27.5% vs. 25.1% on MedChemBench,
  while using 7.2% fewer tokens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:06+00:00'
  input_hash: 22c93d31a4cede7af333ce81c13331e5f42f7dba41ed12c880c4048559bd662e
---

# Introducing new capabilities to GPT-Rosalind

OpenAI's GPT-Rosalind life sciences research model has been updated, combining GPT-5.5's agentic coding and tool-use capabilities with improvements in medicinal chemistry and genomics. Company-reported benchmarks show GPT-Rosalind scoring 27.5% vs. 25.1% on MedChemBench (using 7.2% fewer tokens), 21.6% vs. 20.4% accuracy on GeneBench (31% fewer tokens), and 63.2% vs. 55.8% on LabWorkBench. Two plugins, Life Sciences Research and Life Sciences NGS Analysis, are released for Codex, enabling evidence retrieval, bioinformatics execution (e.g., scRNA-seq QC, bulk RNA-seq FASTQ QC), and interactive viewers for sequences, alignments, and structures.

## Practical use

Readers get the official benchmark numbers and token efficiency comparisons across medicinal chemistry, genomics, and wet-lab protocol assistance, plus plugin examples (ctDNA mutation analysis focused on KRAS G12C, scRNA-seq QC, bulk RNA-seq QC) showing how reasoning translates into executable workflows, and details on trusted-access eligibility.

## Evidence and limitations

All benchmark results are OpenAI's self-reported enterprise evaluation data; MedChemBench, GeneBench, and LifeSciBench were designed by OpenAI, and LabWorkBench uses proprietary data claimed to be uncontaminated but without third-party independent verification. No wet-lab validation or clinical outcomes are reported; the model is offered only to eligible organizations via trusted access with public pricing starting October 5, 2026, and the Novo Nordisk collaboration is described as a self-stated vision without concrete outcome data.

[Source](https://openai.com/index/introducing-new-capabilities-to-gpt-rosalind)
