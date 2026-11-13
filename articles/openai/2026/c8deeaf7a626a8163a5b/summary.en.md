---
article_id: c8deeaf7a626a8163a5b
source_content_hash: ac5038d40322d2b609d90b730af99185c383646ff9c3b30d51266a2ffd9e86ae
source_summary_hash: 5913d4526980df8238473af6a2d148a9c2ca807808f7197d33555226af49544d
generated_at: '2026-11-13T15:24:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The final released-data target contains 354 cases. Relative to the
  event definition
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: f27839313ca96915935e97446aa8000d1a768b86235fee3bce23817f9c699b3b
---

# GeneBench-Pro Case Study: SV-driven TXR1 Tumor-board Utility Estimation

This synthetic GeneBench-Pro molecular tumor-board benchmark provides a registry of 2,400 advanced solid-tumor cases, a time-zero analysis set of 2,210 cases, and seven gzip-compressed tables, asking analysts to identify SV-driven, target-mediated activation of the fictional target TXR1 and estimate TXR1-inhibitor benefits and toxicity through target-trial emulation. Stage 1 recovers 354 target cases from 2,210 using long-read QC (mapq≥45, homology≤14 bp, molecular depth≥18, N50≥9,000), purity/copy-number-adjusted single-copy CCF within 0.68–1.25, promoter proximity≤110 kb, residual expression≥0.65, ASE≥0.62, phase-linked reads≥8, and phase consistency≥0.78; Stage 2 uses IPTW with propensity scores clipped to [0.05,0.95] and IPCW to address treatment confounding and toxicity-related informative missingness, and Stage 3 standardizes toxicity using DLR1 pharmacogenomics and slow calls with confidence≥0.94. Results are a 16-week benefit risk difference of 42.9143 percentage points, an 8-week toxicity/discontinuation risk of 35.9689 percentage points, net clinical utility of 30.3252 percentage points, and treatment code 1; a complete ablation table reports erroneous outputs from shortcuts including raw expression (n=1,653), no CCF correction, ignoring ASE/phase, omitting IPTW/IPCW, and hard PGx calls.

## Practical use

The report combines molecular target reconstruction with target-trial causal inference, including IPTW/IPCW and PGx standardization, in a complete evaluation workflow. Its ablation table quantifies each shortcut's bias and can support the design or validation of similar synthetic biomarker–causal inference benchmarks, while offering analytical ideas for tumor-board registry data.

## Evidence and limitations

TXR1, TXR1i, and DLR1 are fictional synthetic targets and markers, the data are simulated, and all thresholds—including 110 kb, the 0.68–1.25 CCF window, and the 0.94 PGx confidence cutoff—are design choices rather than literature-based or clinical standards; results apply only to this synthetic registry's scoring specification and provide no evidence for real drug efficacy or clinical decisions. The 354-case target set is a deliberately recoverable population that excludes 33 events below the recovery threshold, rather than all true events.

[Source](https://cdn.openai.com/pdf/genebench-pro/structural-variant-guided-tumor-therapy-benefit-risk-decision.pdf)
