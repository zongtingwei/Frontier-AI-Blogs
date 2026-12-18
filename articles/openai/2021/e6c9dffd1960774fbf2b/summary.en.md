---
article_id: e6c9dffd1960774fbf2b
source_content_hash: 55a5354086a1328902e6c6223134427280f4e11377bb8ae06b755e4fcb7619df
source_summary_hash: 37383723c7fc7bfd362d21b93e4daa20f51cbc556093f5bbebb22ef51306776d
generated_at: '2026-12-18T01:59:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It takes less than 100 examples to start seeing the benefits of fine-tuning
  GPT-3
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:37+00:00'
  input_hash: d8f35c4d70b72aee22d58ff18be223df3c99a06a697152ee063a06bd3f7ed7dd
---

# Customizing GPT-3 for your application

This blog introduces fine-tuning GPT-3 with your own data to create a custom version, which can be started with a single command in OpenAI's command-line tool. At the time, OpenAI reported that benefits appear with fewer than 100 examples, with quality tending to improve linearly as examples double, and fine-tuning achieved 2 to 4 times higher accuracy than prompt design on a grade-school math dataset. Customer cases included Keeper Tax (about 500 new training examples weekly, accuracy up from 85% to 93%), Viable (feedback summarization accuracy from 66% to 90%), Sana Labs (60% improvement in generation quality), and Elicit (24% better readability, 17% better accuracy, 33% overall improvement).

## Practical use

Explains when fine-tuning GPT-3 is appropriate, the scale of examples needed to start, and concrete results reported by industry customers at the time, useful for evaluating whether to adopt fine-tuning.

## Evidence and limitations

The customer results were self-reported by the blog at the time without independent verification. Fine-tuning outcomes vary by task and data, so the reported gains do not imply all tasks will achieve similar improvements.

[Source](https://openai.com/index/customizing-gpt-3)
