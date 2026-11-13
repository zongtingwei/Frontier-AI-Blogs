---
article_id: 0817f4ca347754c5703b
source_content_hash: ac41d297d6bdfd9c919da0b1d22b815c52bfa898cd23098c8009f48fa7cbf03e
source_summary_hash: 1859031dbe3564689138253fbd3e8598c189afe73e55e4fa6e3cf35ab7fc890f
generated_at: '2026-11-13T10:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A bug caused this to keep happening every turn for the rest of the
  session
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 33b65f7d9ef8b1691c7be25bb9ac3e713c8b725476107dafc3c5864259cc4ccf
---

# An update on recent Claude Code quality reports

Anthropic attributed some users' reports of quality degradation to three product-level changes: lower default reasoning effort, a bug that kept deleting historical reasoning after idle-session resume, and a system prompt compressing response length. The company said these issues affected Claude Code, the Agent SDK, and Cowork, the API itself was unaffected, and all were fixed by April 20; follow-up measures include expanded internal dogfooding of public releases, stronger per-model evaluation and prompt audits, and phased rollouts.

## Practical use

Offers concrete leads for diagnosing agent quality regressions: check reasoning configuration, context retention, and system prompts together, and cover long-session scenarios like resume from idle.

## Evidence and limitations

This is an official postmortem without full independent reproduction experiments. The 3% drop from a prompt change comes from one evaluation and should not be read as an equal drop across all tasks.

[Source](https://www.anthropic.com/research/april-23-postmortem)
