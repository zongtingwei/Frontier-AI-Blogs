---
article_id: aec434a838fad6164b10
source_content_hash: 4c4fc8c8d04374a9288ef08709ae9f1791c5fbb6a82488e3519862d74a467370
source_summary_hash: c8ae472f65acb5de6e531ca71081eb0a52ab1f359bd91c944edf1aae04d6aeef
generated_at: '2026-12-23T01:40:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieved a 40% reduction in protein production cost
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:41+00:00'
  input_hash: 053e065b5fe72890e0b4d5ab23e7a9ab25e48fde0bc609febb206f831cdcd66f
---

# GPT-5 lowers the cost of cell-free protein synthesis

OpenAI partnered with Ginkgo Bioworks to connect GPT-5 to a cloud-automated wet lab for closed-loop optimization of cell-free protein synthesis (CFPS). Across six closed-loop rounds, the system ran over 36,000 unique reaction combinations on 580 automated plates. After three experimental rounds and two months, with access to computers, browsers, and relevant papers, GPT-5 cut protein production cost by 40% versus the prior best baseline (57% improvement in reagent costs) and proposed reaction combinations more tolerant of the automated lab's low-oxygen conditions.

## Practical use

Explains how the lab-in-the-loop architecture (programmatic checks of experiment executability, batch design, result feedback) can optimize bioprocesses like CFPS that are complex and hard to optimize intuitively; notes that small changes to buffer, energy regeneration components, and polyamines matter greatly, and that when costs are dominated by lysate and DNA, boosting yield is the best lever—useful reference for designing automated experiment workflows.

## Evidence and limitations

Results were validated only on sfGFP and one CFPS system, so generalization to other proteins and systems is unproven; some improvements are sensitive to oxygenation and reaction geometry; protocol changes and reagent handling still need human oversight, and the cost reduction is a company-reported figure.

[Source](https://openai.com/index/gpt-5-lowers-protein-synthesis-cost)
