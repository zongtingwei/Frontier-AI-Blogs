---
article_id: 0fc33b995b409bd33312
source_content_hash: 348c575d9bee5b38c124f2593ccea816c1871202d3e935a65042afc96a571543
source_summary_hash: 5285bd64adcdbc391556c6da3efb22d82692ff2e21a181cf5acdf70255061f3f
generated_at: '2026-11-13T10:47:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Combining Baseline and Nudged variants, Mythos Preview achieves ACE
  on 21 out of 41 CVEs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: 3697cc808f8759b8f60f61937e6a3abdeaf453140ba39b2de1b0484b7ce9cfdd
---

# Measuring LLMs' ability to develop exploits

The article evaluates models' ability to go from triggering a vulnerability to building full exploit chains using ExploitBench, ExploitGym, and an updated SCONE-bench. Anthropic reports that combining both test settings, Mythos Preview achieved arbitrary code execution on 21 of 41 V8 vulnerabilities and completed 157 tasks exploiting specified vulnerabilities in ExploitGym. In smart contract tests it successfully exploited all 12 test vulnerabilities with simulated gains of about $35 million; the authors argue for harder public evaluations and deployment safeguards.

## Practical use

Provides a layered approach to security capability evaluation, distinguishing vulnerability reproduction, exploit primitives, full code execution, and simulated asset loss, while specifying test frameworks and safeguard settings.

## Evidence and limitations

The software benchmarks use already-patched vulnerabilities; ExploitGym baselines disable security mitigations and each model used a different recommended framework. SCONE monetary figures are locally simulated gains, and timelines for capability diffusion are author predictions.

[Source](https://www.anthropic.com/research/exploit-evals)
