---
article_id: 4e8d7ac29fe69b03c9dc
source_content_hash: 20b92cd1eee27db9242ea5a25442ec517e2add5c4d48acd0dbaa0f71f30d6920
source_summary_hash: ce949013074c97611b70baaa171da7e1b9f4b544e8bd2757480ee6353a94c48f
generated_at: '2026-12-16T03:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Meesho tracks the share of bugs mReview catches on its own
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:21+00:00'
  input_hash: 6269778cb574aa625e16defcb487d508d0da16044cceb4268fffe140c6d41941
---

# How Meesho lets AI clear low-risk pull requests

Indian e-commerce platform Meesho describes mReview, an AI code review system built on GPT-6.1 Sol and the Codex SDK. Multiple agents check for functional bugs, security issues, and performance impacts; a separate agent traces call chains to verify evidence, so findings that cannot point to specific code are never posted, and another agent deduplicates findings and publishes only blockers and warnings. The post cites an example where mReview caught an automated test that gave all products the same price and could not fail (a catch blind spot), which engineers fixed before merging. The system also scores each pull request's risk, auto-approving only low-risk changes once all comments are resolved, while high-risk changes go to human review.

## Practical use

The post offers a concrete pipeline design for multi-agent code review: cast a wide net for suspected issues, require verifiable evidence, then deduplicate and tier findings, plus a metric approach that measures tool trustworthiness by developers' comment-resolution rate. It is directly useful for engineering teams building AI-assisted review workflows.

## Evidence and limitations

The content is an OpenAI-published customer case, with results self-reported by Meesho engineers; the blog gives no specific bug-capture or comment-resolution figures. It covers only the company's internal usage and does not demonstrate replicable results in other environments.

[Source](https://openai.com/business/customer-stories/meesho-code-review-codex)
