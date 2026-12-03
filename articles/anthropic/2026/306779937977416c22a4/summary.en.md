---
article_id: 306779937977416c22a4
source_content_hash: e67bb4364ceaba399cd020325e2f00c549571b6fba1d87c3617298887ad4703b
source_summary_hash: 5ed42b71947dd92283068a111c7d06b0eb1044259b928631b3cafa739ef44f08
generated_at: '2026-12-03T01:54:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Your prompts, outputs, agent memory, and session history stay within
  AWS
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:49+00:00'
  input_hash: 0b356e0918df981cf4f40483cfdda4914c0e8f0981919868a0351cf84cb84e33
---

# Claude Managed Agents for Amazon Bedrock is now available in public preview

This announcement introduces the public preview of Claude Managed Agents for Amazon Bedrock, letting Bedrock customers build autonomous agents run and managed by AWS, which handles infrastructure and data processing. Agent tools run in AgentCore Runtime sandboxes in the customer's own AWS account with one container per session; agents can mount S3 files and call MCP tools via AgentCore Gateway, with data staying in AWS and support for IAM, CloudTrail, and encryption at rest. Use cases include codebase modernization, incident management, experiment iteration, and auditing, with early customers including Above Security, Ripple, Nomura Research Institute, and KnowBe4; the service has no extra fee and is billed under existing Bedrock pricing.

## Practical use

Helps AWS enterprise users understand how to deploy long-running Claude agents within Bedrock's governance framework, distinguish between the two deployment options (this versus Claude Platform on AWS), and get started with the documentation.

## Evidence and limitations

The content is an official product announcement in public preview; customer quotes are company-reported results (e.g., a 41% model cost reduction is one customer's self-reported figure) with no independent evaluations, and early-access customer outcomes may not generalize.

[Source](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock)
