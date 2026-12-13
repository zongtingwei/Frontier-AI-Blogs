---
article_id: 29741e0c3c539d6a2765
source_content_hash: af1a7f5cd1583e3d40cc609de70c2a9d3aa7780c29bb8cbc244bcfb7d22d8cdd
source_summary_hash: 17cdfe777852c220f6dc5493a891ba7e77f68281c9f7d9b0debba84c8728116b
generated_at: '2026-12-13T12:40:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 97% of alerts in Insight Health's critical alert channel have closed
  without an engineer having to step in
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:01+00:00'
  input_hash: 4d75c4a810b27767b53589413ab2e121eac5db0023bbbb6745dc0d4348766948
---

# How Healthcare Organizations Use Claude Tag

The blog describes how three healthcare companies — Insight Health, Tennr, and Medallion — use Claude Tag in Slack channels that contain no PHI. Insight Health pairs Claude Tag with its in-house agent Zeus to handle production alerts, reporting that 97% of alerts in its critical alert channel close without an engineer stepping in; Tennr uses Claude Tag to maintain an internal recruiting portal built on Claude Code, completing 15+ tickets in about a month; Medallion uses it to capture payer insurance-rule knowledge, with experts reviewing and correcting answers. Admins can enable Claude Tag per channel and scope connectors to isolate PHI.

## Practical use

Shows how to deploy Slack agents in non-PHI workflows within a HIPAA-regulated industry (channel allowlists, DM restrictions, per-channel connector scoping, access bundles), with three concrete use patterns: alert triage, internal tool maintenance, and domain knowledge capture. It also offers a starting recommendation: pilot in a single channel for two weeks before expanding.

## Evidence and limitations

The 97% alert-closure rate and ticket counts are company-reported figures without third-party verification. Claude Tag was not covered by Anthropic's BAA, so use was restricted to PHI-free channels and connectors; a quota promotion (a $25,000 credit for enterprise activation plus GitHub linking) expired October 1, 2026. Results depend on each company's existing permission boundaries and processes and may not transfer directly.

[Source](https://claude.com/resources/articles/how-healthcare-organizations-use-claude-tag)
