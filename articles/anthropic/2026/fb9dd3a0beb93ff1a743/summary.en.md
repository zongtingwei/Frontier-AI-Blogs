---
article_id: fb9dd3a0beb93ff1a743
source_content_hash: 2ee61c233f1daefdb03901d854b7610650d8bff3d20d7598460ee73f12293f61
source_summary_hash: ecb8aa7f37217209cec7c9f43ca4af9d5eaccbbdd60d62b6dbdfe25b752387c1
generated_at: '2026-12-04T12:17:28+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: tool execution and the files it uses run in an environment
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:28+00:00'
  input_hash: 713baaf46efc938aa9a15a3340614bca8764790151917a2791bdef7b87ecdc0f
---

# Self-Hosted Sandboxes for Tool Execution in Claude Managed Agents

The changelog says Claude Managed Agents could run tools in a sandbox controlled by the user rather than on Anthropic infrastructure, so tool execution and its files ran in a user-configured environment while the agent loop remained on Anthropic infrastructure. Users could run the sandbox on their own infrastructure or use a managed provider such as Cloudflare, Daytona, Modal, or Vercel for compute and isolation; it was in public beta and created from the Environments page in the Claude Console.

## Practical use

Teams can choose and configure the tool execution environment, compute, and isolation while retaining the hosted agent loop.

## Evidence and limitations

The feature was in public beta, and the agent loop was not self-hosted; no performance results, security assessments, or detailed setup steps are provided.

[Source](https://claude.com/changelog/managed-agents-self-hosted-sandboxes)
