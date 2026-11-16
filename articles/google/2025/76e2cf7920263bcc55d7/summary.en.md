---
article_id: 76e2cf7920263bcc55d7
source_content_hash: a1009ca2f85a6bb7e02facf9572b9f0adfa5201d98a4f3a38639d73908a26e15
source_summary_hash: 2ff2b2e9da82fd067a1eb7342d5a1bbd1382e38514313c840d4a6d9d2e0b80c3
generated_at: '2026-11-16T11:22:56+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This experimental feature continuously scans your code to propose improvements
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:57+00:00'
  input_hash: 111cfcc9a1a9a82e47046ac4fde1f1ccac699d426d9147cec5a2d06f5599e3da
---

# Jules adds proactive task suggestions, scheduling, and deployment fixes

The blog introduces proactive maintenance updates to Jules: the experimental Suggested Tasks feature was available to Google AI Pro and Ultra subscribers for up to five repositories, proposing improvements starting from #todos comments that users could review, approve, or dismiss. Scheduled Tasks runs maintenance at a defined cadence, while the Render integration analyzes logs when a Jules PR deployment fails, writes a fix, and opens a PR for review. Google cites the Stitch team’s use of daily agents for performance, security, accessibility, and test coverage tasks.

## Practical use

It offers automation configuration ideas for dependency checks, recurring repository maintenance, and deployment failure investigation, and demonstrates assigning distinct task roles for ongoing maintenance.

## Evidence and limitations

The contribution and efficiency descriptions for Stitch are an internal case study without quantitative comparisons or independent verification; Suggested Tasks was experimental, the subscription and repository limits do not establish current policy, and fix PRs still require review.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/jules-proactive-updates)
