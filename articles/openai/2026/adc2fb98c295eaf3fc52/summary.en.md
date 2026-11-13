---
article_id: adc2fb98c295eaf3fc52
source_content_hash: 553e05142d8f0d99ac8dc169ee520d1e6dc162dbf56e4624eb78f9af0998461c
source_summary_hash: 35bc3bb22a6f9077879d7257d28d9af8f7fc352abbbb38018ffba2d250218b97
generated_at: '2026-11-13T10:46:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The open-source layer is the harness and integration surface; model
  access and managed services remain separate.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 853f42c7fe58f41c84052c8b380f8fa5f3f2e512147b07950b50390394f10ce5
---

# Codex as a platform: build on the open agent harness

The article explains how Codex's open-source harness manages context, tool calls, execution events, sandboxing, and approvals, letting developers embed agents into existing business interfaces. It distinguishes the integration uses of codex exec, the SDK, and the app-server, and uses a fictional logistics app, Relay, to demonstrate fetching business data via MCP, comparing options, and modifying records after human approval. Applications own business rules, data, and UI, while the harness provides a continuously running agent loop.

## Practical use

Helps product and engineering teams choose among script tasks, programmatic workflows, or persistent interactive apps as the integration layer, and offers a reference division of responsibilities for business context, tool permissions, and human approval.

## Evidence and limitations

The open-source scope covers only the harness and integration interfaces; model access and managed services are provided separately. Relay uses fictional data, and cited benchmark gains and enterprise pilot efficiencies cannot be directly extrapolated to other workflows.

[Source](https://developers.openai.com/blog/codex-as-a-platform)
