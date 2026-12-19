---
article_id: dfe7e0c6ff3981408b54
source_content_hash: cc8d32d69dcf24bb5c42033a2eac18159a0c6dd25191f90c7ab3ae0b047c2a78
source_summary_hash: 6f41112a4d611016f7a4b01de93c782b0294c0f3da612619b006c37297502e1e
generated_at: '2026-12-19T06:35:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5.5 matches GPT‑5.4 per-token latency in real-world serving
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:08+00:00'
  input_hash: dad0e383dc7f179c0df88c54d2b8a9773da4a2328ec8103d77ec25275b3da4ea
---

# Introducing GPT-5.5

OpenAI released GPT-5.5 and GPT-5.5 Pro, claiming improvements over GPT-5.4 in agentic coding, computer use, knowledge work, and early-stage research, while matching GPT-5.4's per-token latency in real-world serving and consuming fewer tokens. Reported benchmarks include Terminal-Bench 2.0 at 82.7%, SWE-Bench Pro at 58.6%, GDPval at 84.9%, OSWorld-Verified at 78.7%, GeneBench at 25.0%, and BixBench at 80.5%, plus an internal example of an asymptotic proof about off-diagonal Ramsey numbers found under Lean verification. Cybersecurity and bio/chemical capabilities were rated High (not Critical) under the Preparedness Framework and deployed with stricter classifiers, red-teaming, and feedback from roughly 200 early partners.

## Practical use

Readers can assess GPT-5.5's capabilities, benchmark scores, pricing (early API pricing of $5 per million input tokens and $30 per million output tokens with 1M context; 400K context in Codex), subscription tiers, and security restrictions, and decide whether to adopt the model or apply for Trusted Access for Cyber.

## Evidence and limitations

Evaluations were run by OpenAI itself, with some results from internal evals (e.g., Expert-SWE, investment banking modeling tasks); SWE-Bench Pro is flagged for memorization evidence, and the Tau2-bench telecom result used an untuned prompt with GPT-4.1 as the user model. The research and math examples are early tests and single instances, and Graphwalks 1M-token long-context scores remain clearly below short-context performance.

[Source](https://openai.com/index/introducing-gpt-5-5)
