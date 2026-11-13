---
article_id: 0ed7a8a167fee1d4ad4d
source_content_hash: 907be9b0dc0494694bd85d42495b67d448165bea8a79b01e1f431ebebd1f2ed7
source_summary_hash: dcaad77c1ef90a3b9d540b5739e50e279fb7b2be8c5c1624e4893f0084e7f975
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Rakuten estimates this approach can reduce MTTR by approximately 50%
  when issues occur.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: 57ac0b3390d57d4b2e2800ab6ddfa508b12d4e765818e45bf1fe893a086ba4dd
---

# Rakuten fixes issues twice as fast with Codex

The article describes Rakuten using Codex in incident diagnosis, CI/CD code review, and autonomous development flows, supporting engineering delivery through log analysis, vulnerability checks, and internal coding standards. Rakuten estimates this cuts mean time to recovery by roughly 50%; it also showcases a project with a Python/FastAPI backend and Swift/SwiftUI mobile client whose development shrank from a quarter to weeks. The team now emphasizes clear requirements and verifiable acceptance criteria.

## Practical use

Gives engineering teams a concrete case of embedding coding agents in operations, CI, and project development, especially for using internal standards and acceptance criteria to constrain automated output.

## Evidence and limitations

The recovery-time improvement is a company estimate and the project speedup is a single case; the article provides no controlled experiments, sample distributions, or security-defect data, so equivalent gains for other teams are not guaranteed.

[Source](https://openai.com/index/rakuten)
