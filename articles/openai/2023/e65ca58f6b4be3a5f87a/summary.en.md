---
article_id: e65ca58f6b4be3a5f87a
source_content_hash: 75ead59b70a0839c2f5950085f93ab4768aa472254dfb5e13523867eed23fe93
source_summary_hash: 6ed0596a5f1de7c3a691dacffc3a7256fe5d4b94d0205fed34e9436311afb786
generated_at: '2026-12-18T01:59:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: assembled a team of 40 volunteers to train GPT‑4 on proper Icelandic
  grammar and cultural knowledge
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:26+00:00'
  input_hash: 6c804b27d9ef000d73341cfbac69cb4055937ff1c3138d6a82580e4ed2b9f083
---

# Government of Iceland

Under an initiative by the President of Iceland, the government partnered with OpenAI to use GPT-4 to protect Icelandic, a language at risk of digitally disappearing. The company Miðeind organized 40 volunteers to train GPT-4 via RLHF: each prompt produced four candidate answers, testers picked the best, revised it into an ideal answer, and fed it back into training. The team had previously fine-tuned GPT-3 with 300,000 Icelandic examples with poor results, while RLHF showed effects with only 100 examples.

## Practical use

Shows the concrete RLHF workflow and data requirements for a low-resource language, offering a reusable approach for other language-preservation projects with scarce digital corpora, plus comparison examples of GPT-4 versus GPT-3/ChatGPT on Icelandic translation and cultural knowledge.

## Evidence and limitations

Information reflects conditions at publication; after one round of RLHF, GPT-4 still made Icelandic grammar errors, translation-style errors, and cultural-knowledge mistakes, requiring continued training. The blog noted plans to apply GPT-4 to the voice assistant Embla and Icelandic chatbots.

[Source](https://openai.com/index/government-of-iceland)
