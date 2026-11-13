---
article_id: 8b8325f2109d2ec0818a
source_content_hash: ede838e403eb31339ec6abc49ac6fb4a0c3df76100ef5e6490d03b833d23c741
source_summary_hash: 023676b6e046c3e192b4c29eca120676453fa1f16f3cd85da2b8a06e68ec37c1
generated_at: '2026-11-13T10:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Their architecture breaks complex code analysis into discrete steps,
  allowing Claude to excel at each specific task.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:24+00:00'
  input_hash: bdeb0033725a7197aaa84a6234db8cebe16b3e290ebcf67b1ac6f6a3cb0f6df5
---

# Graphite speeds up code review by 40x with Claude

Graphite built an AI code reviewer on Claude that splits analysis into discrete steps and filters comments through voting, reasoning, and self-checking, focusing on objective defects and generating fix suggestions. The team evaluated models using 500 pull requests containing synthetic and real cases. The company reports feedback time fell from an hour to 90 seconds, a 96% positive rating for AI comments, a 67% suggestion acceptance rate, and about one-fifth of pull requests receiving actionable feedback.

## Practical use

Offers evaluation and implementation guidance for code review tools: build a dataset with known defects, reduce subjective noise, and separately track feedback speed, user ratings, and suggestion acceptance.

## Evidence and limitations

The 40x figure refers to feedback wait time, not proportional reduction of the full review or development cycle. Positive ratings, acceptance rates, and comment coverage do not substitute for defect recall or false positive rates, nor alone prove parity with human review.

[Source](https://claude.com/customers/graphite)
