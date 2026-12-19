---
article_id: e46d28eec38083e80815
source_content_hash: 78e9b4f640d1dc13c8ca0e274520d13853d6b0b4210c2f9f3f8dd88443d0985d
source_summary_hash: d4033f04080ab83fe21ae7a93aef8ac2cfe9d9b0c1ad2e6c7844e794815c8515
generated_at: '2026-12-19T06:34:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduced errors by 46% compared to GPT-5.4 and became the first model
  to surpass 50% accuracy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:36:49+00:00'
  input_hash: 290d06cb906c54c108d1e7e0ea6a71019c1f4a40b407c1f88e88462ab787ec22
---

# Databricks Brings GPT-5.5 to Enterprise Agent Workflows

A Databricks blog post describes offering GPT-5.5 to customers for agent workflows. On the enterprise document benchmark OfficeQA Pro in an agent-harness setting, GPT-5.5 reduced errors by 46% compared to GPT-5.4 and became the first model to surpass 50% accuracy on that benchmark. The post attributes the gains mainly to improved parsing of scanned PDFs and legacy documents, plus more reliable retrieval and fewer unnecessary search detours in multi-step task orchestration. Customers can access the model via the AI Unity Gateway and use it in workflows built with AgentBricks and the Agent Supervisor API to coordinate parsing, retrieval, and execution.

## Practical use

Useful for understanding the officially reported performance differences between GPT-5.5 and GPT-5.4 on enterprise document parsing and agent workflow tasks, and the access options Databricks offered at the time (AI Unity Gateway, AgentBricks, Agent Supervisor API).

## Evidence and limitations

The results are company-reported figures on Databricks' own OfficeQA Pro benchmark, citing its employee Singhvi. The blog provides no evaluations beyond that benchmark, independent verification, or production-environment performance data.

[Source](https://openai.com/index/databricks)
