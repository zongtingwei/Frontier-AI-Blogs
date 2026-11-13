---
article_id: 317c602c9ad5d59661ec
source_content_hash: 5ee36aafc206135818925d8806a7a02c3147200218ddeb31c8d7e7af0a660f45
source_summary_hash: 48eece4ff8dbe8b0e23df3233eb8b760d5b29e609ea11a33d3d5a9197a670ced
generated_at: '2026-11-13T10:52:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: After we integrated everything into one tool all the engineers use,
  the time dropped.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: ae67ab733c9b1a6091b7b080ff5b97dd73a4dbc20324104b41d9a927bccadb33
---

# Inside Delight.ai's AI/ML team: Building internal tools with Claude Code

The interview describes Delight.ai using Claude Code to build a unified conversation debugger and automated regression testing tools that compare actual vs. expected behavior and batch-generate test conversations before release. The interviewee says consolidating previously scattered manual processes cut production-issue fix cycles from about a week to one or two days and roughly doubled weekly PR counts; the team also evaluates models per task and dynamically routes between Bedrock and the direct API for reliability.

## Practical use

Offers reusable debugging and release practices for customer-support agent teams: real-issue test sets, persona- and scenario-driven simulated conversations, customer QA acceptance, and multi-path routing for fault tolerance.

## Evidence and limitations

Time savings and PR growth are company-reported and cannot be attributed to the model alone, nor do they directly measure code quality or customer issue resolution. Fully autonomous improvement without human involvement, voice, and long-term memory remain future work.

[Source](https://claude.com/customers/delightai-qa)
