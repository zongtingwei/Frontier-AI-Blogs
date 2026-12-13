---
article_id: 1c14759126e516b36ed1
source_content_hash: 56a0596838690cf812cffd811d82799d2b49b6dbf9f04bd621c776e3f19bd101
source_summary_hash: 2d5cdf31960ed2de050938ad83adf2e44bfa3e09a9ec0935a9a0ed95cea21e38
generated_at: '2026-12-13T12:40:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the classifier caught more dangerous actions than developers did when
  clicking through permission prompts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:47+00:00'
  input_hash: 47bc270e18cdb78a7ab3f063ac03d8742c5fb044e4a54e5289bf83a8b14440b0
---

# Running auto mode in production

This post describes Claude Code's auto mode, where a classifier evaluates each agent action and blocks potentially harmful operations instead of requiring manual per-action approval. Anthropic's internal evaluation claims the classifier caught more dangerous actions than developers clicking through permission prompts, and that reducing session interruptions let Claude run 9x longer continuously. It documents three companies: Nuro uses it for overnight long-running research agents iterating on evaluation metrics; Gusto uses it for cross-repo and MCP ops tasks, reporting about 10% of sessions contain an interception; and Garner Health rolled it out company-wide to 550 people as a standardized SDLC process.

## Practical use

Shows typical production deployment patterns for auto mode, including blocking high-risk commands like recursive deletes, preventing sending messages on behalf of humans, managing MCP permissions via a proxy layer, and the traits of tasks suited to long-running agents (clear, quantifiable evaluation signals). Useful reference for planning enterprise agent permissions and telemetry.

## Evidence and limitations

Catch-rate and 9x-duration figures come from official internal evaluation and team self-reports, not independent verification; Gusto's 10% interception rate is based only on that team's session analysis since mid-May 2026. The cases reflect specific companies' configurations and task types, and results may not generalize.

[Source](https://claude.com/resources/articles/auto-mode-in-production)
