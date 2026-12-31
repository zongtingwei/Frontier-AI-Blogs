---
article_id: 37e4452e64c861cffe83
source_content_hash: 0cc704861558f7e885b93172a9955428d41d750f05aae68340fba2fe943a3bb0
source_summary_hash: 87ea73d5a31270cf89ce396f6c15ff1e84550617581b52ef28ba26f243067a37
generated_at: '2026-12-31T05:26:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a Fortune 1000 automotive customer reduced its mean time to remediate
  critical vulnerabilities by 75%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:51+00:00'
  input_hash: ab500861eaf4fb17e775f7f7fc8a6c598c1ad069e1995ee7ca01f0bdf405dee8
---

# Cogent and OpenAI build cyber defense factories for enterprises

The blog describes how Cogent Security builds Cyber Defense Factories using models such as GPT-6.1 Sol, GPT-6 Astra, and GPT-5.6, with a Context Engine maintaining an enterprise knowledge graph and agents handling the workflow from vulnerability investigation to verified remediation. Agent Policies and the TRACE policy enforcement engine perform deterministic permission checks before tool calls, high-risk operations can run in an isolated sandbox, and customers can choose investigation, approval-gated, or bounded auto-remediation modes. The company reports that a Fortune 1000 automotive customer cut mean time to remediate critical vulnerabilities by 75%, and a Fortune 500 IT services customer achieved 5x vulnerability triage throughput.

## Practical use

It explains a concrete architecture for applying LLM agents to enterprise vulnerability remediation, including a contextual knowledge graph, deterministic policy checks, sandbox isolation, and approval workflows as layered security controls, plus cost trade-offs in choosing models by task complexity.

## Evidence and limitations

The remediation efficiency and throughput figures are Cogent's own reported customer results with no independent third-party verification; the product features and model lineup reflect the state described at the time of the blog post.

[Source](https://openai.com/index/cogent-security)
