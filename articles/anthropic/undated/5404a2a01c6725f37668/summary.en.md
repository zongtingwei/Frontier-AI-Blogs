---
article_id: 5404a2a01c6725f37668
source_content_hash: c1cde5bfb9f5c41c181cf84f0768a4e73827f05c37a5f2a2311e2035ed5ba3b1
source_summary_hash: 9edb26e6070502d02197327eadf5f37acf1f1ea99cdccd9395eabf7b319a9729
generated_at: '2026-11-13T10:56:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude generates a fix, and CircleCI pipelines validate it.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:16+00:00'
  input_hash: 454412de7d3348772c9487812682d56f9a7e3dbadfbeece00a287a3ae1300c20
---

# How CircleCI built a code validation agent with Claude

The article describes how CircleCI used the Claude Agent SDK to build Chunk, an agent that reads build logs and historical test results and fixes maintenance issues in sandboxes created per customer configuration. Changes are validated by CI pipelines, with the agent iterating on failures before submitting pull requests that pass checks. The company reports that over 80% of tasks are automatically triggered by failures and that the rate of tasks converting to completed pull requests has more than doubled since launch; predictive test selection also reduces test time.

## Practical use

Offers a reusable engineering pattern: use an existing CI environment as the basis for execution and validation, connecting fix generation, test feedback, and human code review.

## Evidence and limitations

Passing pipelines only means configured checks were satisfied, not that the code is fully correct; the 75% average test-time reduction corresponds to Smarter Testing and cannot be fully attributed to Claude's fix capability.

[Source](https://claude.com/customers/circleci)
