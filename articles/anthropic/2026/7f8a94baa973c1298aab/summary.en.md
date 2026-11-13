---
article_id: 7f8a94baa973c1298aab
source_content_hash: 3518f8462e998159af320fb2f209c9c5af2de4205f5028fb618ef0bb87de3b55
source_summary_hash: 528dd2c21da671bb5c02d353a27b3c334d5e3079ec199face6f1266ec94e2891
generated_at: '2026-11-13T15:45:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These manually verified counts serve as a reference standard
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:01+00:00'
  input_hash: c0ab065b17a0e03843f2c44d5284304a3a296095317e4063c9d99b1a1f7459b1
---

# How Deterministic Viral Data Access Improves Scientific Agent Retrieval Reliability

The report evaluates the accuracy and reproducibility of scientific agents retrieving public viral sequence data using the manually verified VirBench benchmark: 120 queries covering 40 pathogens, each combining 1–9 filters, with counts from the NCBI Virus web interface as references and six agents each evaluated three times. The authors introduce gget virus, a deterministic retrieval tool that standardizes query semantics, processes metadata and sequences in stages, and supports failure recovery; average agent accuracy ranged from 16.9% to 91.3% without an explicit requirement to use it and rose to 90.0%–99.7% when its use was required, with repeat-run stability of 0.92–1.00 and generally lower runtimes and tool-call counts. In a repeated 24-hour stress test, median storage per query was 0.4 MB versus 2.2 and 2.6 MB for two baselines, while providing more metadata fields; these results measure retrieval-count agreement and resource use, with some failed or unparseable agent runs retried or excluded, and do not demonstrate downstream biological discoveries or clinical benefits.

## Practical use

The study offers a reference for evaluating scientific agents' data access by separately checking retrieval accuracy, repeat-run stability, resource use, and erroneous reprocessing of tool outputs. It can inform traceable dataset construction and retrieval-quality audits.

## Evidence and limitations

Determinism assumes a fixed database state, while the tool still depends on remote services, network access, and upstream annotation quality; matching counts alone cannot establish that every returned record is correct, and the unreleased full VirBench limits independent verification. Model results are snapshots of the versions and evaluation settings used, the handling of failed runs affects interpretation, and residual parameter errors and unnecessary postprocessing prevent conclusions that agents can reliably complete entire research workflows.

[Source](https://arxiv.org/pdf/2606.06749)
