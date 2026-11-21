---
article_id: 93cf5219423968c027a9
source_content_hash: 7baccbc6fa28c82e6cfa46cb9b65f28c0e14f10958e722578e86035670c76f87
source_summary_hash: c1d5c2ab177c93ba830eb087b46e418856f7a621e1d6935c0d4dd020710317ce
generated_at: '2026-11-21T03:17:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a long-running product agent from Google Labs that connects to your
  codebase and live metrics
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:08+00:00'
  input_hash: a5baae01bd668ad1bf7231e62c50e74c5f1967ddcff962ee24ef9aa1b0154d74
---

# Google Labs Introduces Stitch Loop: A Long-Running Agent for Continuous Product Improvement

Google Labs announced Stitch Loop, a long-running agent that connects a codebase and live metrics to continuously find and fix issues after a product ships. It ingests product context via 180+ integrations, custom MCP servers, or local uploads, and works in a four-step loop of suggestions, plans, builds, and retrospectives, writing code in a cloud sandbox and submitting GitHub PRs that require human review before merging. It ships with three default loops—security, latency, and accessibility—where the security loop combines Gemini 4 Carbon with DeepMind's CodeMender to scan for vulnerabilities, and users can create custom loops such as improving checkout conversion.

## Practical use

Readers can learn the product's workflow and integration options, use it as a service layer for coding agents or get daily insight digests via @stitch in Slack. Those interested can join a global waitlist, with Google AI Ultra users prioritized.

## Evidence and limitations

This is Google's official product announcement blog, i.e., vendor self-description with no third-party reviews or real-world performance data. Availability was limited to a waitlist at the time, so actual usability and performance remain unverified.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop)
