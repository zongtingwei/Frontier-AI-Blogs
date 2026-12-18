---
article_id: 31066a8ed5c3a077637d
source_content_hash: 0467f666397bd2fee3a0d705541228b783bc7ce067765cd209b57ab6659a6e36
source_summary_hash: c499eeee03c41f314e5cebda9337f1c079fada572b1d9ef2d3f47df0fae35d78
generated_at: '2026-12-18T01:59:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’re releasing the largest version (1.5B parameters) of GPT‑2 along
  with code and model weights
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:44+00:00'
  input_hash: 2dc2010d7646064ca1f0dcf682dff16721c17091bf90db680a5fcb8706ecf839
---

# GPT-2: 1.5B Release

OpenAI released the final and largest 1.5B-parameter version of GPT-2 under its staged release plan, with code and model weights to help detect GPT-2 output. A Cornell survey found the 1.5B model's text credibility rated 6.91/10, slightly above the 774M (6.72) and 355M (6.07) models, and Middlebury CTEC found extremist groups could fine-tune the model to generate propaganda across four ideological positions (white supremacy, Marxism, jihadist Islamism, anarchism). OpenAI's own detection model caught about 95% of 1.5B-generated text but was deemed insufficient on its own, requiring metadata, human judgment, and public education; no clear misuse evidence was seen at the time, and OpenAI released a model card and preliminary qualitative assessments of gender, race, and religion bias.

## Practical use

Useful for understanding the release decision rationale, the capabilities and limits of the detection model, and concrete responsible-release practices like model cards and bias assessments; the detection model and output dataset are hosted on GitHub for synthetic-text detection research.

## Evidence and limitations

Credibility scores come from the Cornell partner survey, the ~95% detection rate is self-reported, and OpenAI explicitly judged it insufficient for standalone detection. The misuse conclusion reflects observations at the time ('no strong evidence'), the bias probing is a non-comprehensive in-house qualitative assessment, and the model card is based on Mitchell et al.'s Model Cards paper.

[Source](https://openai.com/index/gpt-2-1-5b-release)
