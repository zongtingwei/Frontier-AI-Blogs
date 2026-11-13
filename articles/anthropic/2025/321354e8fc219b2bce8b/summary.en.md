---
article_id: 321354e8fc219b2bce8b
source_content_hash: 9e83c21b966ff20455184f2d346de205110fac6df3aff5ca3b944f440ab2e476
source_summary_hash: 185c84bdfa50eeafea1ae6c39459ae902b7c4212de026a4238921e2c21183d27
generated_at: '2026-11-13T15:25:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We evaluated our agent across 100 Python packages covering 933 modules
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: c04050559acfa5b2c8e7fb63a34cc88759699809257137603613f34dd5f3b66f
---

# Agentic Property-Based Testing: Finding Bugs Across the Python Ecosystem

The report introduces an LLM-agent property-based testing (PBT) workflow that prompts Claude Opus 4.1 through Claude Code to read code and documentation, propose within-function and cross-function properties, generate and execute Hypothesis tests, verify failures, and produce reports with reproduction scripts and optional patches, without training a new model. Evaluation covered 933 modules across 100 Python packages, including the standard library, selected third-party packages, and a random sample from the 5,000 most-downloaded packages, producing 984 reports involving 786 modules over 136.6 hours at an API cost of $5,474.20; in the manually reviewed sample, 56.0% were valid bugs and 32.0% were both valid and worth reporting, while among the final 21 highest-scoring reports, 18 were valid and 17 worth reporting. Researchers manually reported five issues, four with patches, of which three patches were merged, including a fix for negative samples from NumPy's Wald distribution; extrapolating from the 56% validity rate, the report estimates $9.93 per valid bug and characterizes this as an upper-bound estimate of practical deployment cost.

## Practical use

The workflow can automatically construct invariants, round-trip tests, and cross-function tests for Python modules, then generate minimal reproductions and candidate patches. Sampled validity rates, per-module costs, and the prompting workflow help maintainers plan manual review and estimate audit budgets.

## Evidence and limitations

Not all 984 reports were manually reviewed: the 56% and 32% rates came from 50 reports randomly sampled from the top 80% by initial evaluation score, initial reviewer agreement was only κ=0.31, and the false discovery rate had a 95% confidence interval of 30.2%–57.8%. Agents can mistake intentional behavior for bugs, as illustrated by semantic ambiguity in a python-dateutil case; findings are limited to Python, Hypothesis, and Claude Opus 4.1, and $9.93 is an extrapolated estimate rather than a measured cost for each bug.

[Source](https://arxiv.org/pdf/2510.09907)
