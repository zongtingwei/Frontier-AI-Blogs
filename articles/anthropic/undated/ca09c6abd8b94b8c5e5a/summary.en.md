---
article_id: ca09c6abd8b94b8c5e5a
source_content_hash: 45ad10578e9001d2f74ffef659dea19e3cf127c527cfcb602b986a095215a1a2
source_summary_hash: 7a4e0fdf862643e7fd67fdab47541e21b1a1b9330635cf48c6a2b0e26c7874e5
generated_at: '2026-11-13T10:51:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Junie follows a four-step workflow that balances autonomy of the agent
  with developer control
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:25+00:00'
  input_hash: 94a30abf45cc815686846f50e85ed307b61d4f10cb8daae94a31987aab634f7e
---

# JetBrains builds developer tools with Claude in Amazon Bedrock

JetBrains integrates Claude via Amazon Bedrock into IDE features and its multi-model coding agent Junie, used for documentation generation, refactoring, and complex development tasks. Internal benchmarks report a 19% improvement in documentation generation metrics and a 59% improvement in refactoring success (measured by syntactic correctness) versus an unnamed model. Junie's workflow accepts tasks, explores the project, submits a plan for developer review, then implements and tests code, balancing autonomy with developer control.

## Practical use

Useful for seeing how to embed model capabilities in an IDE, select models via task benchmarks, and design a coding agent with plan review before changes.

## Evidence and limitations

The comparison model, datasets, and full evaluation methodology are not disclosed. chrF text similarity and syntactic correctness do not directly indicate factual accuracy of documentation or functional correctness of code, and task completion rates apply only to their benchmark scope.

[Source](https://claude.com/customers/jetbrains)
