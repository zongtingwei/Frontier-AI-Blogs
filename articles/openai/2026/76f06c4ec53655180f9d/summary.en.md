---
article_id: 76f06c4ec53655180f9d
source_content_hash: 64275f151bd48b2941114c76c13a24d52e7b478b32c102143335e93d1b18c115
source_summary_hash: 46200887a8444be36c2e7234798c75830f4b0518ff37373ea4d6930c0b3e0c1a
generated_at: '2026-11-13T15:25:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GeneBench addresses this gap with 103 evaluations targeting quantities
  of direct practical relevance
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 0014d222c923e701e16a2bece9957e7d7eede19fc945041a633035e4c8b1b98f
---

# GeneBench: A Benchmark for Multi-Stage Genomics Inference Agents

GeneBench evaluates end-to-end analysis from error-prone omics data to quantitative conclusions through 103 tasks across 10 domains, using constructed simulations that require quality control, measurement-error handling, selection-bias correction, confounding control, and model selection across 3–13 interdependent inference decisions per task (median 6); agents receive minimal prompts, staged files, and general-purpose Python scientific libraries in a sandbox without internet access or specialized bioinformatics tools, with binary scoring against recoverable targets and calibrated tolerances, plus ablations checking that plausible but incorrect approaches yield clearly different answers. Across 14–60 valid runs per model–task configuration (mean 28.7), GPT-5.5 at xhigh achieved a mean pass rate of 25.0%, GPT-5.5 Pro in a separate Pro evaluation harness achieved 33.2%, and the strongest external baseline, Gemini 3.1 Pro, achieved 11.2%; repeated-run pass rates remained below 20% on 60.2% of tasks for GPT-5.5 Pro and 62.1% for GPT-5.4 Pro. Manual trajectory review found that pass rates declined as decision chains lengthened, with models often noticing local diagnostic signals but failing to translate them into subsequent corrections or model choices, leading the report to conclude that this capability remains unreliable.

## Practical use

The benchmark supports comparisons of agents' end-to-end scientific data analysis, long-chain inference, and correction after diagnosis, while domain-specific tasks and failure trajectories help identify weaknesses such as missed quality checks and inadequate handling of selection bias. Its LDL-C GWAS case also provides reproducible designs and ablation examples for phenotype calibration, inverse probability weighting, and variant quality control.

## Evidence and limitations

These are model evaluations on simulated benchmarks, not validation in real research, wet-lab experiments, or clinical settings, and the tasks do not reproduce real analyses' documentation gaps, data scale, or study-specific anomalies. Binary scoring cannot distinguish partial completion from failure at the first step; Pro and mainline results use different harnesses and are reported separately, unequal run counts affect interval precision, Anthropic models were excluded because of terms-of-service restrictions, and cost and human-time comparisons are illustrative estimates only.

[Source](https://cdn.openai.com/pdf/6dc7175d-d9e7-4b8d-96b8-48fe5798cd5b/oai_genebench_benchmark.pdf)
