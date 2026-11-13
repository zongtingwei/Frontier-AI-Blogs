---
article_id: c6a20cc9ce8ea68921df
source_content_hash: 59e23dcd477684c3157b3b71e08e538978076c8189a51380f257bde5ea793dcb
source_summary_hash: 85df2998eb2f7bf2c75ead577c6a566b9d178877560345a4c1cccee0582e414b
generated_at: '2026-11-13T10:45:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: designed to gather real-time telemetry and take real-time action in
  the agent harnesses we deploy.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 34a177bd3dfb6b6c535562ab4e6d83e9441ab17e3a28541ee7005f6cbbb9756a
---

# Uber's CISO on building an insider threat program for AI

The article interviews Uber CISO Philip Martin on adapting employee-facing insider threat management to AI agents, focusing on accidental misuse and privilege escalation. Uber introduced its open-source AI Detection and Response tool for collecting agent telemetry and responding in real time, and discussed combining Anthropic classifier signals with an enterprise LLM gateway. Martin advocates continuously discovering new behaviors, updating protection rules, and retaining enterprise control over data access and remediation.

## Practical use

Provides a reference for designing agent security architecture: integrating runtime telemetry, model risk signals, access gateways, and real-time intervention into a unified detection-and-response workflow.

## Evidence and limitations

The content is mainly an executive interview and architectural vision, with no detection accuracy, false positive rates, or incident-reduction data. Enterprise Frontier Safeguards integration with ADR is described as an intended direction, and multi-agent threat modeling remains forward-looking.

[Source](https://claude.com/resources/articles/uber-s-ciso-on-building-an-insider-threat-program-for-ai)
