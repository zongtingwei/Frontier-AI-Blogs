---
article_id: 0fc33b995b409bd33312
source_content_hash: cfafce1ad91c701391f1b85b891df01b84b6a67f0173207e8e9d9a04d4ee437b
source_summary_hash: 5f6bca5cd2f3ece0d1bd393716963739696b7265780f300e13ea00019ed52ffd
generated_at: '2026-12-14T12:41:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: decomposes the exploit development process into 16 distinct capabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:18+00:00'
  input_hash: 28f549a0406ab7fb5e6bdafdacc7e940b09c4360785df1eb22830d5217a13d35
---

# Measuring LLMs' ability to develop exploits

Anthropic evaluated Claude Mythos Preview's ability to build end-to-end exploits using three benchmarks: ExploitBench (41 patched V8 vulnerabilities, decomposing exploit development into 16 capabilities across 5 tiers), ExploitGym (898 OSS-Fuzz, V8, and Linux kernel vulnerabilities), and the smart-contract exploit benchmark SCONE-bench. The company reports Mythos Preview led all tested models, achieving arbitrary code execution on 21 of 41 CVEs in ExploitBench and simulated theft of about $35 million in SCONE-bench. The authors argue such capabilities will commoditize as models spread and call for more high-quality public benchmarks.

## Practical use

Shows how LLM exploit-development capability is quantitatively evaluated and how benchmarks are designed (capability tiering, programmatic verification, anti-cheating measures); security teams can use these public benchmarks to assess model risk, and researchers can reproduce tests via the open-source SCONE-bench.

## Evidence and limitations

Results are Anthropic-reported, partially verified by benchmark authors but still self-reported by a company; all tests ran in local or controlled environments on already-patched vulnerabilities and do not represent real-world attack success rates. SCONE-bench gains were converted to simulated dollar amounts at historical exchange rates, and Mythos Preview is a restricted-release model (Project Glasswing), not generally available.

[Source](https://www.anthropic.com/research/exploit-evals)
