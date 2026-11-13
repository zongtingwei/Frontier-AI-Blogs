---
article_id: 7308324765742141543c
source_content_hash: d7a05254425f6de6be063a79366467c9583c789ca4e9b04c9264ef485351c59c
source_summary_hash: a1e25af399dbefb721cde09140c457c95bf248c19a5b091f64bddf08ff130cae
generated_at: '2026-11-13T10:56:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Atlassian put Claude behind the workloads where the cost of a wrong
  answer is highest.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:16+00:00'
  input_hash: f1de02f929e58cd29b134a4f1bd25d7a196637fee8aa7093620305b59f24587f
---

# How Atlassian builds AI agents teams can trust with Claude and Google Cloud

The article describes Atlassian's multi-model platform on Google Cloud, where Claude handles complex, long-running tasks across Rovo Chat, CLI, and Max experiences. Models are chosen based on team-evaluated quality and cost: general customer agents default to Gemini Flash, while complex tasks combine Claude, Teamwork Graph context, and admin-controlled execution environments. Company-reported results show over five million agents running customer business processes in a single month, plus an internal demo generating video from a Jira board.

## Practical use

Provides an architectural reference for enterprises designing model routing, business context integration, and agent permission management, and illustrates assigning models by task complexity.

## Evidence and limitations

Scale and quality/cost improvements are company-reported without verifiable benchmarks; the five million agents are not all Claude-driven. Rovo Max was in early access at the time, and an internal demo does not indicate general reliability.

[Source](https://claude.com/customers/atlassian)
