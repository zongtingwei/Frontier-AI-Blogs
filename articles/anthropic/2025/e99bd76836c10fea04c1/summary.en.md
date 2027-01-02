---
article_id: e99bd76836c10fea04c1
source_content_hash: 611b0670af42dfcabf56b7f51c8b85320a84641ed40d6f8d841997f622d8bdb8
source_summary_hash: ba7674f8d1e7996622889b000c459e11232e668f4cea5b990ab8bda2291ace58
generated_at: '2027-01-02T14:28:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: similar levels of coding performance but at one-third the cost and
  more than twice the speed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:29:36+00:00'
  input_hash: 7de1984a2d9c242ca415696206e54ae7ed91df3cc1003eea751376fcb5ae5977
---

# Introducing Claude Haiku 4.5

Anthropic's blog introduces Claude Haiku 4.5, a small, low-cost, fast model. It reports coding performance close to Claude Sonnet 4 at one-third the cost and more than twice the speed, with some tasks like computer use even exceeding Sonnet 4. Pricing is $1/$5 per million input/output tokens under the API name claude-haiku-4-5, available via API, Amazon Bedrock, and Google Cloud Vertex AI as a replacement for Haiku 3.5 and Sonnet 4. Safety evaluations show a lower rate of alignment-related misbehavior than Sonnet 4.5 and Opus 4.1, with limited CBRN risk, so it was released under ASL-2 standards.

## Practical use

Helps readers learn the small model's pricing, availability, and official benchmark comparisons, and judge whether Haiku 4.5 suits low-latency scenarios such as real-time chat, customer service, pair programming, rapid prototyping in Claude Code, and parallel subtasks in multi-agent setups.

## Evidence and limitations

The performance and safety conclusions are Anthropic's own self-reported benchmarks and automated alignment evaluations, current as of the blog post's release. The ASL-2 classification rationale is detailed in its system card; this post contains no third-party verification.

[Source](https://www.anthropic.com/news/claude-haiku-4-5)
