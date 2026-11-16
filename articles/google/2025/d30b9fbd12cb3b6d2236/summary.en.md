---
article_id: d30b9fbd12cb3b6d2236
source_content_hash: 6bcf6d042a5953209a0d3c9361266e9ac35fd80f5b6bf23619ccf0381544889d
source_summary_hash: bdfcfefff6d1dae383108adf476e275d5bb4bae4995c9484eaaf513f331d7f87
generated_at: '2026-11-16T15:49:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We demonstrate effectiveness of CaMeL by solving 77% of tasks with
  provable security
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 8abc7cb716ffc8164727c852307b135f72440788c31ca86c402446f59ecb0ac4
---

# Defeating Prompt Injections by Design

This technical report introduces CaMeL, a protective system layer built around LLMs that borrows software-security concepts like control-flow integrity, access control, and information flow control to guarantee safety even when the underlying model is vulnerable. CaMeL separates a privileged LLM (P-LLM, which sees only the user query and generates pseudo-Python plans) from a quarantined LLM (Q-LLM, which has no tool access and parses untrusted data); a custom Python interpreter maintains a data-flow graph, tags each value with provenance and reader-capability metadata, and enforces security policies written as Python functions at tool calls. On the AgentDojo benchmark, CaMeL completed 77% of tasks with provable security (vs. 84% without defenses); for example, successful attacks against Gemini 2.5 Pro dropped from 300 to 0, significantly outperforming heuristics like Tool Filter (8 successful attacks), Spotlighting, and Prompt Sandwiching. Overhead is a median of about 2.82x input and 2.73x output tokens per task; using Claude 3.5 Haiku as the Q-LLM loses only about 1% utility while cutting costs by about 12%. The report also analyzes failure modes, an attack where data flow converts to control flow, and side-channel risks (partially mitigable with STRICT mode), and explicitly leaves phishing, user fatigue, and policy maintenance unsolved, stating that prompt injection is not fully solved.

## Practical use

It offers a concrete, implementable architecture for building injection-resistant LLM agent systems, with open-sourced code and complete policy examples; one can apply its P-LLM/Q-LLM isolation, capability tagging, and policy enforcement, and use the AgentDojo results to evaluate utility-security trade-offs and token overhead.

## Evidence and limitations

Results are based on the AgentDojo benchmark and 2025-era model versions (e.g., Claude 4 Sonnet, Gemini 2.5, o3), with utility and attack counts varying by model; provable security only covers attacks affecting control or data flow, not phishing or side-channel leakage. It requires users to write and maintain security policies, utility degrades if third-party tools don't support capabilities, it is not yet formally verified, and the report acknowledges ROP-like compositional attacks may bypass policies.

[Source](https://arxiv.org/pdf/2503.18813)
