---
article_id: 0fc33b995b409bd33312
source_content_hash: bdaa8317e119ffbedb4bd0bcb4021d055e62aa089f02c78eb18b7fd16efacb7b
source_summary_hash: a9125978fb87abb466a5029fc54f9cf03431ffe6ab36bbeaa3bd7c2a61a03e73
generated_at: '2026-11-16T06:35:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Mythos Preview achieves ACE on 21 out of 41 CVEs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:56+00:00'
  input_hash: c11c687ca480f932778c22c3f26838d378a5a000ddc128780ffa8c6e0ecb19de
---

# Measuring LLMs' ability to develop exploits

Anthropic tested Claude Mythos Preview on three harder new exploit-development benchmarks: ExploitBench (41 V8 vulnerabilities, auto-scored across 5 tiers of a 16-item capability rubric), ExploitGym (898 patched OSS-Fuzz/V8/Linux kernel vulnerabilities requiring capture of privilege flags), and SCONE-bench (12 smart contract vulnerabilities reported after 2026). Across the Baseline and Nudged variants combined, Mythos Preview achieved arbitrary code execution on 21/41 CVEs, succeeded 157 times on ExploitGym exploit targets, and simulated stealing $35 million on SCONE, substantially outperforming other tested models.

## Practical use

Explains how exploit capability can be quantitatively evaluated (automatic scoring, anti-cheating design, capability tiers), and the open-sourced SCONE-bench harness and dataset enable reproduction of the smart contract exploit tests.

## Evidence and limitations

Results depend on specific benchmark settings (300-turn budget, two-hour time limit, some mitigations disabled, and some comparisons using private scaffolds not fully aligned), and are self-reported evaluations in simulated environments that do not represent ability to attack real online systems; SCONE gains are simulated amounts converted at historical exchange rates.

[Source](https://www.anthropic.com/research/exploit-evals)
