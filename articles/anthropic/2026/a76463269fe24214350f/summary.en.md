---
article_id: a76463269fe24214350f
source_content_hash: 04531a3bf80bf9b9b9f2112da162ad3b648a27d098dce1ba195940b737071e94
source_summary_hash: 34843d74864adf50293edfc98d615b826bd98ca5fdb07061d49ccb4101ee5159
generated_at: '2026-12-13T12:41:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our p50 TTFT dropped roughly 60% and p95 dropped over 90%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:25+00:00'
  input_hash: afd204da81f6b6083d4b770940a3456b31f3df302a0fec30b44b74122d134e79
---

# Scaling Managed Agents: Decoupling the Brain from the Hands

Anthropic describes Managed Agents, a managed service on the Claude Platform that decomposes agents into three independently replaceable interfaces: session (an event log), harness (the loop that calls Claude), and sandbox (the execution environment). The blog says a single-container coupled design made failures hard to debug and left credentials inside the container vulnerable to prompt injection; after decoupling, p50 TTFT dropped roughly 60% and p95 dropped over 90%, and MCP proxies and Git repo tokens let sandboxed code run without touching credentials.

## Practical use

Useful for understanding architecture for long-running agent systems: isolating volatile implementations behind stable interfaces, security patterns for moving credentials out of the sandbox, and context management that treats session logs as queryable objects outside the context window—all applicable to building your own agent infrastructure.

## Evidence and limitations

This is Anthropic's official design writeup of its own service; the performance figures (TTFT reductions) are self-reported without experimental detail. Interface capabilities and availability follow official documentation and may change with product updates.

[Source](https://www.anthropic.com/research/managed-agents)
