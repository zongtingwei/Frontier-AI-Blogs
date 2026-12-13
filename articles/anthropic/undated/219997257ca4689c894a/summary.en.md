---
article_id: 219997257ca4689c894a
source_content_hash: 25d31d647a8bdbb7dd9cf208baef65c7120ddc7079fc4a60feb979d9e74e4320
source_summary_hash: 93dc5419ac330272d96706951b353b8d3960b4e0ef729cba20925c996b6135ed
generated_at: '2026-12-13T12:43:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Vapi’s milestone for sustained platform usage, when they build voice
  agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:43+00:00'
  input_hash: 4a8c136fc34d5f055bf52eee64a47d5829800ff03bcbde31c47c3c338e19aae0
---

# Vapi turns natural language into production voice agents with Claude

The post describes how Vapi built Composer, an assistant that lets users create, configure, and debug voice AI agents through natural-language conversation, using Claude and the Claude Agent SDK. The team chose Claude after comparison testing, citing reliable function calling and consistent outputs, and shipped Composer to general availability in 2.5 months with a 5-person team. Company-reported metrics say Composer users are nearly 3x more likely to reach 100 call minutes, recover from a failed first call 3x more often, and that natural-language onboarding doubled initial activation (10 call minutes).

## Practical use

Shows how an enterprise platform builds a production agent with the Claude Agent SDK, including multi-model comparison methodology, modular architecture (runtime router, tool directory, tool search), and activation-rate-based impact evaluation.

## Evidence and limitations

Data come from Anthropic's official customer story and Vapi self-reported metrics; results are observational comparisons against non-Composer users without stated controls for self-selection bias, and the reliability assessment is Vapi's own testing with no third-party validation.

[Source](https://claude.com/customers/vapi)
