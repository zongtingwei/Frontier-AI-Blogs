---
article_id: afd2d1340446eeb32619
source_content_hash: 161988878e38897dd23262dfce492b33155f6e77fa51b4ab7f2beab319513e73
source_summary_hash: 6393eb5d3e3c32915b02f01aa79f8cc4e91ddb86a60540855373921421bb798f
generated_at: '2026-12-13T12:41:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: models are rapidly reducing the required resources, time, and skill
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:05+00:00'
  input_hash: f8eacddb2b5301486a3b098473d178141e58f0649bf07662fbf75c32aedb8858
---

# Preparing Your Security Program for AI-Accelerated Offense

Anthropic's security team, drawing on Project Glasswing experience, offers seven defensive recommendations: shorten patch windows using the CISA KEV catalog and EPSS prioritization, prepare for an order-of-magnitude increase in vulnerability reports, add static analysis and AI-assisted code review in CI, proactively scan your own codebases for existing vulnerabilities, adopt 'assume breach' designs such as zero trust and hardware-bound credentials, maintain an exposure inventory and use AI for external red teaming, and shorten incident response times. The post also provides quality standards for submitting vulnerability reports to open source maintainers, plus a simplified action checklist for small organizations without security teams.

## Practical use

Security teams can audit themselves directly against the seven recommendations; the post includes reference framework tables for KEV, EPSS, SLSA, OpenSSF Scorecard, and MITRE ATT&CK, useful for patch prioritization processes, AI vulnerability scanning pilots, and emergency change authorization workflows.

## Evidence and limitations

The claim that vulnerability discovery volume will rise sharply within 24 months is an official prediction, not measured data. Descriptions of AI-assisted scenarios (automated triage, patch generation, autonomous red teaming) are based on Anthropic's own observations without specific quantitative results, so adopters should verify independently; the model name Claude Mythos Preview reflects release information at the time.

[Source](https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense)
