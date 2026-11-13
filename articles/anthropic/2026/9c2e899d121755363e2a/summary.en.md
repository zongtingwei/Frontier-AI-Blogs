---
article_id: 9c2e899d121755363e2a
source_content_hash: fdcc362f9baa7f343dfa1137da27268954e172081bb9bf0a08715dbb86398bb0
source_summary_hash: 3a5e5831bcbd55aabf1f2c9f22a7da35097589b58b5b43764c518332ee7b2594
generated_at: '2026-11-13T10:44:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Security checks open findings against the code that changed
  and marks them fixed when the fix lands
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 3495c042ae4c57364d9bb17fbcb41e5b7cd57c1b455661753453e4357cb398ae
---

# Claude Security now scans continuously and tracks fixes

The article describes a Claude Security update, then in public beta for Claude Enterprise, that first establishes a deep-scan baseline and then scans periodically according to the risk and complexity of code changes, closing findings once fixes land and reopening them when issues recur. Multi-repo projects, a team knowledge base, and editable threat models are used to judge risk in the context of the deployment environment, and each finding includes a severity rating and an explanation of attack reachability. APIs, webhooks, MCP, and role-based permission controls support integrating findings handling into existing engineering workflows.

## Practical use

It gives security teams concrete checkpoints for evaluating continuous vulnerability management, including cross-service analysis, environment context, fix-status verification, and integration with development tools and permission systems.

## Evidence and limitations

Finding counts and customer feedback are officially disclosed, with no false-positive or false-negative rates or independent verification provided. Automatically marking fixes is not a complete security guarantee, and the beta scope and offers applied only to the period and conditions described.

[Source](https://claude.com/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes)
