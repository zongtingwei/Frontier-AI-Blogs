---
article_id: c3d1bbdfab443c537394
source_content_hash: ef7a2c7aa6ca4184714e15651d6f791082056cdbafbb1492aa1d93d05cd2df36
source_summary_hash: 76a264bfce39ccb9b906d9f2ee784b9226ee4f09f96450430a05cce7d5d56abf
generated_at: '2026-11-13T10:42:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: You operate the Managed Agents server, its database, and the workers
  where agents run
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:08+00:00'
  input_hash: 77bd7836ddf6d2e79191c5ba6b5a1cc7f7a480470ee8e8528da463eb33f69e32
---

# Operate Claude Managed Agents inside your security perimeter

The article introduces self-hosted Claude Managed Agents, then in private beta, which lets enterprises run the agent control service, sandboxes, credential management, and session databases on their own cloud or on-premises infrastructure, and choose the channel through which model requests are sent. The security design includes separating the execution framework from sandboxes, injecting credentials outside the sandbox, restricting reachable hosts, and exporting full session records via OpenTelemetry, while developers use the same core API as the hosted service.

## Practical use

Helps enterprises assess deployment responsibilities and data boundaries for a self-hosted agent platform, clarifying which components they operate themselves and which model requests still go to the chosen service.

## Evidence and limitations

The feature was in private beta at the time, and self-hosting does not mean model inference runs entirely locally. ZDR applies only to requests sent to Claude when the organization already has such an arrangement, and the article provides no independent security validation.

[Source](https://claude.com/resources/articles/self-hosted-claude-managed-agents)
