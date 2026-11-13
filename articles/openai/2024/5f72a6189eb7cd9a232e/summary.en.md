---
article_id: 5f72a6189eb7cd9a232e
source_content_hash: 607d9d712a07cd7ae5ad647ca08966af890afa971cdf7d1592e0354336ff5b22
source_summary_hash: d29b5ec3857e2f16cdb122761ba920dc0c982a1ed38d38498af985fb7d5f64bd
generated_at: '2026-11-13T10:50:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a smaller GPT model that was able to deliver similarly performing results
  but with 60% fewer tokens.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: 87066ba5cd7c7bc78b4ba6ec6473e8d88a15c891398da7002b35ca641001f7ec
---

# Indeed uses OpenAI to deliver contextual job matching to millions of job seekers

Indeed added GPT-generated personalized explanations to Invite to Apply, describing why a candidate's experience matches a job, and reduced scaling costs via data augmentation, human annotation, and fine-tuning a smaller model. The company reports the fine-tuned model maintained similar performance with 60% fewer tokens, with staged experiments scaling to nearly 20 million messages daily; versus the traditional version, application starts rose 20% and a metric called downstream success rose 13%.

## Practical use

Demonstrates adding explanatory text on top of existing recommendation algorithms, and balancing business impact and inference cost through A/B testing, annotated evaluation, and model fine-tuning.

## Evidence and limitations

Results are company-reported; the article does not fully define downstream success or provide statistical details, the 13% gain cannot be read as a 13% increase in hires, and results apply only to the described recommendation experiment.

[Source](https://openai.com/index/indeed)
