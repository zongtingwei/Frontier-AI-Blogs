---
article_id: d1406200c99ecf17fe68
source_content_hash: 894d64857dba887e8745c305842c2cc1457b8db32daecfbd38011728625a7cbe
source_summary_hash: f184e23ec55dd26b12b21e2b4276ac8529a63b61dc97d34ea3047f594cbbefbc
generated_at: '2026-12-17T05:41:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a first draft of the Model Spec, a new document that specifies how
  we want our models to behave
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:33+00:00'
  input_hash: f4f5dd486d8d2fba8a73c530e57269be67f5d2344f90541037674829f9e0dcf2
---

# Introducing the Model Spec

On May 8, 2024, OpenAI released the first draft of the Model Spec, a document specifying how its models should behave in the OpenAI API and ChatGPT. It has three layers: objectives (helping developers and users, benefiting humanity, protecting OpenAI's reputation), rules (following the instruction chain, obeying laws, not providing harmful information, respecting creators' rights, protecting privacy, not generating NSFW content), and default behaviors (asking clarifying questions when needed, expressing uncertainty, not trying to change users' views). At the time, OpenAI planned to use it as guidance for researchers and AI trainers doing RLHF work and to explore whether models can learn directly from the document.

## Practical use

Useful for understanding OpenAI's official framework for behavioral trade-offs at the time, such as developer instructions taking precedence over user instructions and offering only information rather than regulated advice in sensitive domains, providing a reference for discussions of AI behavior-spec design.

## Evidence and limitations

This was the first draft from May 2024; OpenAI explicitly noted it was incomplete and would be adjusted over time, with an updated version released in February 2025. The examples in the document only illustrate the behavioral rules and do not constitute experimental validation of effectiveness or safety.

[Source](https://openai.com/index/introducing-the-model-spec)
