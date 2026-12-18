---
article_id: 05f50cbbba641aba7856
source_content_hash: 3f6b3e71a1827bbf21c5e6cd47761a6b436019fb159a3ac442375ff87c38694d
source_summary_hash: 1df6b29cd66e8b4bbf4f7dc0888fe2aa80f29994d667932c68819439eea9c9ce
generated_at: '2026-12-18T02:48:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These tools are being used internally, only at OpenAI
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:45+00:00'
  input_hash: 450b115ccc5b9ec9d7c04f2da7dc3d6cfd4733cd91a1ab83f174611ad489ed80
---

# Improving support with every interaction at OpenAI

OpenAI's blog describes its internally rebuilt customer support operations model, consisting of three parts: interaction surfaces (chat, email, phone, and in-product support), a continuously improved knowledge base, and evaluation and classifiers built jointly by software and humans. The system is built on the Agents SDK, Responses API, Realtime API, and Evals, and supports dynamic actions such as refunds, invoicing, and incident inquiries; support agents participate in writing eval cases, proposing classifiers, and lightweight automation. The blog states the model is for internal use, with the goal of shifting from handling tickets to improving the system with every interaction.

## Practical use

It explains the components of OpenAI's internal support operations model, the API/SDK building blocks used, and the rethinking of support agents' roles, serving as a reference for designing AI support systems.

## Evidence and limitations

This is OpenAI's self-described internal practice with no published data, metrics, or independent verification; the blog explicitly states these tools are used only internally at OpenAI, and their external availability is unspecified.

[Source](https://openai.com/index/openai-support-model)
