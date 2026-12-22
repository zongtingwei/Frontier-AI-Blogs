---
article_id: 3b4e959bd5949ae25fdc
source_content_hash: 60a20ad922e3feacaaf9a4a4ea5aef5e817c3d153f89cffa0f79b22f419b034c
source_summary_hash: 64ac666979e935f662bf910cc44acfcefb943969f0a916e469a54b890a37415f
generated_at: '2026-12-22T05:58:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Stateful Runtime Environment that runs natively in Amazon Bedrock
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:45+00:00'
  input_hash: 7d943d1183e25d87e7ebb368d4c534f5ff2ad96b9fe3bb0f38ce7b1c2f951dd8
---

# Introducing the Stateful Runtime Environment for Agents in Amazon Bedrock

OpenAI and Amazon jointly introduce the Stateful Runtime Environment running in Amazon Bedrock, powered by OpenAI models and optimized for AWS infrastructure. It addresses the problem that stateless APIs struggle to support multi-step production workflows, automatically carrying work context including memory and history, tool and workflow state, environment usage, and identity and permission boundaries. Use cases include multi-system customer service, sales operations, internal IT automation, and financial processes with approval and audit trails, and it runs within the customer's AWS environment to fit existing security and governance rules.

## Practical use

Helps AWS customers understand how the runtime reduces the burden of building agent orchestration layers themselves: state storage, tool calls, error handling, and long-running task recovery are handled by the runtime so teams can focus on business logic; useful for evaluating whether multi-step agent workflows requiring approval and audit should migrate to this environment.

## Evidence and limitations

The blog states the runtime is 'coming soon' in Amazon Bedrock and was not yet live at publication; the content is a product introduction with no pricing, performance benchmarks, or customer case data.

[Source](https://openai.com/index/introducing-the-stateful-runtime-environment-for-agents-in-amazon-bedrock)
