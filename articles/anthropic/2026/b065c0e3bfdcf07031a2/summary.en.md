---
article_id: b065c0e3bfdcf07031a2
source_content_hash: 72f7b6bb8070a98c39c93e820a465798f95eacac2b3500cb1b51172b60786466
source_summary_hash: 0f879f191eb318e8448adc1ac0e8fabc0e88efa5487946a3fb8b574fd45dea0d
generated_at: '2026-12-04T12:17:01+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It blocks anything a rule doesn't allow and logs every decision
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:01+00:00'
  input_hash: 5c133874a0643a2af8a5eaf037778534e1dc9f0a4155aba38fc09b02438092d4
---

# Claude Managed Agents Add NVIDIA OpenShell as a Runtime

Agents built with Claude Managed Agents already ran in isolated sandboxes, and NVIDIA OpenShell could serve as the runtime for a self-hosted sandbox in public beta. OpenShell is open source under Apache 2.0 and enforces rules outside the agent over its tools, files, network connections, and data, blocking anything not allowed and logging every decision so teams can limit and review agent activity.

## Practical use

Teams needing a self-hosted runtime can use external rules to constrain resource access and decision logs to support security review and auditing.

## Evidence and limitations

The integration was in public beta, and the post provided no performance, compatibility, security-effectiveness, or independent-validation results. It also disclosed that NVIDIA is an investor in Anthropic.

[Source](https://claude.com/changelog/managed-agents-nvidia-openshell)
