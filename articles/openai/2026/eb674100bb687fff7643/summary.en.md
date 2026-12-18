---
article_id: eb674100bb687fff7643
source_content_hash: 831db29b1f38f78c0733ae7fe18bcf49e48b6c29564ff1e83bf3ccaeec62d0e3
source_summary_hash: 030abeb372db3743b717cfa769983e21011bd739ab2cf4b7724ae58efd13447f
generated_at: '2026-12-18T01:58:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑6 Astra took 50% less time to finish complex tasks vs. GPT‑5.6
  Sol
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:23+00:00'
  input_hash: 85175a78c5c769ccf98931b1dbe093345bd6aaa6d26c1022455476b9e636cdcc
---

# Basis official case study: GPT-6 Astra completes tax workbook 2x faster

Basis compared GPT-6 Astra with GPT-5.6 Sol in its agents: on a complex 50-tab tax workbook, GPT-6 Astra took about 50% less time and scored about 20% higher on internal evaluations. The company has the model dynamically adjust reasoning effort by task difficulty and preserves cache, lowering cost and response time. The model also infers user intent from broader context (e.g., when to ask questions, marking assumptions, following templates), reducing the need to write rules for individual scenarios.

## Practical use

Shows a concrete approach for evaluating model efficiency and cost in long-task agent scenarios via comparison testing and dynamic reasoning effort, with evaluation dimensions including template adherence, verifying primary tax sources, and self-checking results.

## Evidence and limitations

Data comes from Basis's internal evaluations on a single workbook task; it is company-reported, reflects only their agent scenario, and does not indicate general capability. The 20% figure is approximate and the blog provides no third-party verification.

[Source](https://openai.com/index/basis-tax-workbook-with-astra)
