# Defeating Prompt Injections by Design

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c3719f6ce73eecf45e3764debef8a3d8ff8c9233b37d128c558b694ec3790cc7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-24

This technical report introduces CaMeL, a protective system layer built around LLMs that borrows software-security concepts like control-flow integrity, access control, and information flow control to guarantee safety even when the underlying model is vulnerable. CaMeL separates a privileged LLM (P-LLM, which sees only the user query and generates pseudo-Python plans) from a quarantined LLM (Q-LLM, which has no tool access and parses untrusted data); a custom Python interpreter maintains a data-flow graph, tags each value with provenance and reader-capability metadata, and enforces security policies written as Python functions at tool calls. On the AgentDojo benchmark, CaMeL completed 77% of tasks with provable security (vs. 84% without defenses); for example, successful attacks against Gemini 2.5 Pro dropped from 300 to 0, significantly outperforming heuristics like Tool Filter (8 successful attacks), Spotlighting, and Prompt Sandwiching. Overhead is a median of about 2.82x input and 2.73x output tokens per task; using Claude 3.5 Haiku as the Q-LLM loses only about 1% utility while cutting costs by about 12%. The report also analyzes failure modes, an attack where data flow converts to control flow, and side-channel risks (partially mitigable with STRICT mode), and explicitly leaves phishing, user fatigue, and policy maintenance unsolved, stating that prompt injection is not fully solved.

## Practical use

It offers a concrete, implementable architecture for building injection-resistant LLM agent systems, with open-sourced code and complete policy examples; one can apply its P-LLM/Q-LLM isolation, capability tagging, and policy enforcement, and use the AgentDojo results to evaluate utility-security trade-offs and token overhead.

## Evidence and limitations

Results are based on the AgentDojo benchmark and 2025-era model versions (e.g., Claude 4 Sonnet, Gemini 2.5, o3), with utility and attack counts varying by model; provable security only covers attacks affecting control or data flow, not phishing or side-channel leakage. It requires users to write and maintain security policies, utility degrades if third-party tools don't support capabilities, it is not yet formally verified, and the report acknowledges ROP-like compositional attacks may bypass policies.

[Source](https://arxiv.org/pdf/2503.18813)
