---
article_id: 045ef5cf3e7868a858c3
source_content_hash: f78cb78caac8214d157c6c9045d81426c1fddca734ed19207f65dfca31478388
source_summary_hash: 572f3ccd8501ce483e98a04fb27a42f53cf8f8739969b377d36e70a15b05e1f4
generated_at: '2026-11-13T15:45:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the model only earns the payout if all applicable tests pass.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:01+00:00'
  input_hash: 1cc591a76559792a8650fe37c12b132387458d75f619cbfe090b4402ece38ea6
---

# SWE-Lancer: Evaluating Model Capabilities and Economic Value Through Real Freelance Software Tasks

SWE-Lancer comprises 1,488 tasks posted by Expensify on Upwork with historical payments totaling $1 million: 764 implementation tasks scored using Playwright end-to-end tests verified in three rounds by professional engineers, with payment credited only when all applicable tests pass, and 724 technical proposal selection tasks assessed against the original engineering managers' choices, with 99% agreement in additional human verification. Evaluations provided pre-fix repositories in offline containers and primarily used single attempts: the strongest model at the time, Claude 3.5 Sonnet, scored 26.2% on implementation and 44.9% on proposal selection in the public Diamond subset, earning a simulated $208,050, or 41.5% of the available $500,800, while leaving most tasks unresolved; trajectory analysis showed that models often located relevant files but missed cross-component root causes and edge cases. Increasing reasoning effort raised o1's implementation pass rate on this subset from 9.3% to 16.5%, and repeated attempts also helped; a cost estimate suggested 33.5% savings from allowing o1 five attempts before handing failures to humans, but assumed rapid identification of correct solutions, with generalizability further constrained by the single repository, historical payments, and potential training contamination.

## Practical use

The benchmark offers a reference for evaluating both implementation and technical proposal judgment using hidden end-to-end tests, human review, and metrics weighted by historical payments. It also supports research comparisons of the costs and benefits of reasoning effort, retries, and human handoff strategies.

## Evidence and limitations

These results apply to specific model versions, agent frameworks, and tasks: simulated payments are not actual freelance earnings, estimated savings are not measured enterprise deployment outcomes, and the tasks concentrate on bug fixes in one repository with limited infrastructure or development-from-scratch coverage, no model follow-up questions, and no image or video inputs in the main setup. Single samples introduce variability, public tasks may have entered training data, and preliminary open-source model results used only one random seed and the default framework, potentially undereliciting their capabilities.

[Source](https://arxiv.org/pdf/2502.12115)
