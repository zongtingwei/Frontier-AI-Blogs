---
article_id: cf0f501eec5a04f428bb
source_content_hash: c1693f8e43e33b37997af74832bdd664b50c485849ff024dc9ea264cc387fc81
source_summary_hash: 169daaa4ab2ca8cff738f0bb542de71181fdd933d396b54b90bbfd35ff043c4f
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: During pre-training, LLMs learn to be predictive models that are capable
  of simulating diverse personas
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 3953ec6b684d0ed07ea269b351aa00f148f32eebbce2ff1a0485dee9e0bcc5c9
---

# The Persona Selection Model: Why AI Assistants might Behave like Humans

The article proposes the Persona Selection Model (PSM): LLMs learn in pre-training to simulate diverse personas, and post-training selects and refines an Assistant persona whose characteristics become a major determinant of assistant behavior. Drawing on anomalous generalization, behavioral observations, and interpretability research, the authors discuss training context, positive AI role samples, and persona-representation audits, while comparing alternative explanations involving the underlying model, the role-selection mechanism, and whether narratives could produce additional agency.

## Practical use

Provides a research framework for analyzing unexpected post-finetuning behavior, prompt-context effects, and persona representations, useful for designing training data and alignment audit hypotheses.

## Evidence and limitations

PSM is an explanatory framework awaiting precise definition and testing, and the authors do not establish its completeness. Human-like behavior and shared representations do not prove subjective experience, and existing interpretability evidence may suffer selection bias.

[Source](https://alignment.anthropic.com/2026/psm)
