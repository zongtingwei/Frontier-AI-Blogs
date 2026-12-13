---
article_id: 574c45e55a3d4421e5c2
source_content_hash: dcca56ba5b6661b2c66f096c05499a67cded66c51da3b5cff895ec43fc6cc661
source_summary_hash: 76ea1974973657102512d670c8d55aefdf5ed3df647000685444b8b3b24b6d69
generated_at: '2026-12-13T12:43:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: migrated the 50,000-line Python library into an 18,413-line Go codebase
  in roughly 20 hours
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:44+00:00'
  input_hash: 661ae754dfd6e53493780fe6cec61a5ed7fec1ddcb6b8cbd716d1281b61da629
---

# Wiz migrates a 50,000-line codebase with Claude Code, achieving 2x performance gains

The DSPM team at cloud security company Wiz previously parsed PDFs in Go by running pypdf inside a sandbox, which limited performance and gave inconsistent results. Engineer Levin, assisted by Claude Code, migrated the 50,000-line Python library into an 18,413-line Go codebase in roughly 20 hours (10 hours development plus 10 hours testing), versus a manual estimate of 2–3 months. After launch, PDF processing speed improved at least 2x; the team also used "polymorphic zero-knowledge debugging" to fix 20–30 issues without touching customer data, and within two days migrated a 20,000-line fastText C++ library to Go.

## Practical use

Offers a practical workflow for large-scale language migration, including feature-flag gradual rollout and privacy-preserving debugging for sensitive data, plus a viable path to using AI coding tools in place of costly manual migration when mature language libraries are lacking.

## Evidence and limitations

The figures come from a Wiz team self-reported customer case (published by Anthropic); the migration time, 2x performance gain, and 20–30x output are team estimates or self-reports and were not independently verified. Results depend on the specific codebase and team usage, and are not guaranteed to reproduce in other projects.

[Source](https://claude.com/customers/wiz)
