---
article_id: 727a086e87de25259cc9
source_content_hash: a3c9832770850cc28fbce131eaef19c86ce9fd276c650ba9b9a872b3c353a319
source_summary_hash: 5df773b02da9db4059e41eee94b71be1723b2cdbf898d169ddd868c35e79b144
generated_at: '2026-11-13T10:48:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: is sent to Anthropic for inference, and the session transcript is stored
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: d0a50661f9b610c8e476feb58c7250c17fac51bc56084bac34d1f6d63d13b70b
---

# Run Claude Code sessions on your own compute

The article introduces the then-public-beta self-hosted environment for Claude Code, which can start sessions from web, mobile, desktop, or scheduled tasks, executed by runners inside the customer's network with fixed-capacity and on-demand scaling options. Repository checkouts, build artifacts, and session files stay on customer infrastructure, but prompts, responses, and tool results are still sent to Anthropic for inference and session transcripts are stored; each session uses a separate checkout directory, and platform teams handle operations.

## Practical use

Helps enterprises judge whether internal network access, custom toolchains, and compliance needs justify self-hosting costs, while clarifying the distinction between where code executes and where inference data flows.

## Evidence and limitations

Self-hosted execution does not mean local model inference or that no data leaves the premises. At the time it was limited to Team and Enterprise organizations, off by default, unsupported for ZDR, and requires ongoing maintenance of runner images and related orchestration services.

[Source](https://claude.com/resources/articles/run-claude-code-sessions-on-your-own-compute)
