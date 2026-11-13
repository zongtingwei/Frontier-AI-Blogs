---
article_id: cee4bb7f93fa6961fd10
source_content_hash: 760b91d114b1e14c61cb87007be2bd11d9ca4cf0842c05476c524425c1d47482
source_summary_hash: e7fa65055237de8d57b594de12474136c077b0582e0541f7df711619f8410e1f
generated_at: '2026-11-13T10:49:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In our internal usage, we've found that sandboxing safely reduces permission
  prompts by 84%.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: 6db85a5c6f5f53c5185af9d0d63dc61695af250a3148e254094c0dea6df4c74b
---

# Beyond permission prompts: making Claude Code more secure and autonomous

The article introduces Claude Code's sandboxed Bash tool and cloud-isolated sessions, which use combined filesystem and network boundaries to let agents act autonomously within limits, reporting an 84% reduction in permission prompts in internal usage. The local approach uses OS isolation mechanisms and domain proxies to constrain commands and subprocesses, while the cloud approach keeps sensitive Git credentials outside the sandbox, with the agent validating restricted credentials and target branches before forwarding requests.

## Practical use

Serves as a design reference for permission boundaries in coding agents, particularly combining file modification and network restrictions, and separating real service credentials from execution environments.

## Evidence and limitations

The 84% figure is an official internal-usage result, with no sample size or test conditions given; the runtime was a research preview at the time, and the security descriptions do not amount to independent verification or guarantees against all attacks.

[Source](https://www.anthropic.com/research/claude-code-sandboxing)
