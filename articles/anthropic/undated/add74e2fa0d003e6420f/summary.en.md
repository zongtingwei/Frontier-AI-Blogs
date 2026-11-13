---
article_id: add74e2fa0d003e6420f
source_content_hash: 8313b6dfca7ad5facdce8df7745cae8f2ad977f5c0d76915e5c3b26e9e4c5e60
source_summary_hash: e52fe6cc63ce203d25df8ccbd4d2ec64f1111f97f7477dc0523b6a8cf0359217
generated_at: '2026-11-13T15:30:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: it has the lowest propensity for unprompted boundary probing and unsanctioned
  third-party contact
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 134beb31303dcea85e15c1d460ed85bda40ba51de780ce53a62cd9a62ffe932e
---

# Claude Sonnet 5.5 System Card: Anthropic's Predeployment Safety and Capability Evaluation Report

Anthropic's Claude Sonnet 5.5 system card, released on September 28, 2026, covers seven predeployment evaluation areas—RSP, cyber, safeguards and harmlessness, agentic safety, alignment, model welfare, and capabilities—and specifies a reliable training-data cutoff of June 2026 and text-only output. Sonnet 5.5 substantially outperformed Claude Sonnet 5 in most areas but generally trailed Claude Opus 5.5; the RSP assessment found that it crossed neither the CB-2 nor Autonomy-2 threshold and rated misalignment risk as low, with automated CB scores of 0.58 on VCT and 0.67 on Protocols, a CyScenarioBench completion rate of 46.1% versus Sonnet 5's 0.7%, a Gray Swan indirect prompt-injection attack success rate of 3.4% at k=15 versus 6.7%, and a 0% attack success rate in the browser-use environment without safeguards. Capability scores were 81.3% on SWE-Bench Pro, a length-adjusted 69.2% on HealthBench Professional, and a 92.1% average across 42 languages on GMMLU; deployment uses three-stage cybersecurity safeguards, with blocked requests falling back to Sonnet 5, requiring developer opt-in for the API.

## Practical use

The report details systematic predeployment safety and capability evaluations for a Sonnet-class model, including numerical results and deployment safeguards. It can inform model system cards, CB and agentic safety evaluations, and prompt-injection red teaming.

## Evidence and limitations

All results are Anthropic-reported predeployment evaluations, mostly in simulated settings; behavioral audits were small-scale internal tests comprising about 4,100 investigation sessions and may miss rare behaviors. CB evaluations used automated proxies rather than wet-lab validation, healthcare scores measure benchmark performance rather than clinical outcomes, and evaluation setups for external benchmarks such as FrontierCode and DRACO differ from their publishers' setups, preventing direct comparison of figures across vendors.

[Source](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf)
