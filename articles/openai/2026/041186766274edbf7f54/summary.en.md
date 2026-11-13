---
article_id: 041186766274edbf7f54
source_content_hash: a9776d73a431b4133a25bb1c1d509a0b9860728c14cab5d5b1dfe27166d3aafb
source_summary_hash: ad69d8e9c1e44b95aca7d8aa6535a6dd4a5b37706848aaf563a6a0ee4873613e
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In the primary suite, rule-guided variants recovered 98% of the required
  custom findings
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: c80b12153671161965f6ef3b34863a60cae933c74d1d303b7fb67e6bbd5252d4
---

# Custom Code Review rules for Codex

The article describes using AGENTS.md to give Codex Code Review directory-scoped custom rules, converting team knowledge such as compatibility constraints and data boundaries into citable review criteria. OpenAI reports that in the primary suite of evaluations containing known violations and security counterexamples, rule-guided variants recovered 98% of the required custom findings versus a 58.3% baseline. The author recommends writing rules that state constraints to maintain and safe alternatives, and validating them with violations, security cases, and unrelated changes.

## Practical use

Well suited for turning recurring human review comments into a small set of specific repository rules, and clarifying which checks should remain in CI.

## Evidence and limitations

Results come from OpenAI's specific evaluations and do not directly represent accuracy or false-positive rates across all repositories; overly broad rules may add noise, and code review still requires tests, branch protection, and human approval.

[Source](https://developers.openai.com/blog/custom-code-review-rules-for-codex)
