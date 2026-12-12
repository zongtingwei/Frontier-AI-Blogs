---
article_id: dfe7e0c6ff3981408b54
source_content_hash: 85ed4834e30003afb8b7ec7f5ee825f1f2371d3d494ab8f60198db1db639fa00
source_summary_hash: 5045a18351bf37aba7044564dedda18f5a642cc7ad2614acaefbf12902b7cdfb
generated_at: '2026-12-12T02:42:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it achieves a state-of-the-art accuracy of 82.7%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:32+00:00'
  input_hash: 2a1f15925699e1d4f3a05ba27dcb4d24c7fd0ebf3dc3dddc89555c01b6e4821b
---

# Introducing GPT-5.5

OpenAI's blog announces GPT-5.5 and GPT-5.5 Pro, focused on agentic coding, computer use, knowledge work, and research workflows. Officially reported scores include 82.7% on Terminal-Bench 2.0, 58.6% on SWE-Bench Pro, 84.9% on GDPval, and 78.7% on OSWorld-Verified, with improvements over GPT-5.4 on GeneBench, BixBench, and FrontierMath, while serving at GPT-5.4's per-token latency and using fewer tokens for the same Codex tasks. On safety, cyber and bio-chemical capabilities are rated High, stricter cyber risk classifiers were deployed, and Trusted Access for Cyber opens access to vetted defenders.

## Practical use

Provides official benchmark data on coding, long context, tool use, and cybersecurity, plus API pricing ($5 per million input tokens, $30 output) and availability, and OpenAI's deployment and trusted-access policy for high cyber capability, useful for deciding whether to adopt the model in engineering and research workflows.

## Evidence and limitations

The content is officially self-reported benchmark results and early tester feedback; evaluations ran in research settings at xhigh reasoning effort and may differ from production outputs. Some labs have pointed to evidence of memorization in SWE-Bench Pro, and scientific cases (such as a Ramsey number proof and gene expression analysis) are individual examples, not general or causal conclusions.

[Source](https://openai.com/index/introducing-gpt-5-5)
