---
article_id: 0c72b1da11988a216fdc
source_content_hash: df3ff43011eb6871f3f6e83a0941d707ca26e65e4750e6aa97a791dd91701235
source_summary_hash: d5153b3b60230f112e144cb966f0719da3d485fbfe96ae3e19903735a9ef7cff
generated_at: '2026-11-13T10:45:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the agent loop that handles orchestration, context management, and
  error recovery stays on Anthropic's infrastructure
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 60b9abcd9e874fefb401f6b580ff70a5f43696f88855cc31edefad2549de1b31
---

# A new approach to agent security with Claude Managed Agents and NVIDIA

The article describes a layered security setup for Claude Managed Agents with NVIDIA OpenShell: orchestration, session state, and credentials sit outside the sandbox, while tool execution can be deployed in a company-controlled self-hosted environment. OpenShell enforces default-deny policies constraining file, network, and data access outside the agent, logs decisions, and uses a policy prover to confirm reachable scope under the rules. The article cites use at Clay and Rogo and notes Managed Agents were in public beta at the time.

## Practical use

Offers an architectural reference for enterprises separating an agent's control layer from its execution layer, deploying self-hosted sandboxes, and auditing least-privilege policies.

## Evidence and limitations

The orchestration loop still runs on Anthropic infrastructure, so self-hosted execution is not full-stack local running; policy reachability proofs do not guarantee the whole system is vulnerability-free, and no independent attack-and-defense testing results are provided.

[Source](https://claude.com/resources/articles/giving-companies-more-control-over-their-ai-agents-with-nvidia)
