---
article_id: 31066a8ed5c3a077637d
source_content_hash: 35f93d57a19154095a0518330bd6a39d74144490993a48680a121d3bc36f9c5a
source_summary_hash: c69378e9c85fb2be5627c5a6aa3f151533dc3fadfbfa87db15bc49f35d3fbb22
generated_at: '2026-11-13T10:47:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: People gave the 1.5B model a “credibility score” of 6.91 out of 10.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: 6155191299d0eb889b77701a4bab3e4ed07600d7eb1b091d117e0f91f3fe7af1
---

# GPT-2: 1.5B release

The article announces the release of the 1.5B-parameter GPT-2, completing the staged release plan, along with code and model weights to aid detection of generated text. Partner research found this version's human-perceived credibility was only slightly higher than the 774M version, but the model could be fine-tuned to generate extremist propaganda. OpenAI reported its internal detection model detected about 95% of this version's generated text, while noting detection remains difficult, bias evaluation was incomplete, and no strong real-world misuse evidence was seen at the time.

## Practical use

A historical case for studying staged model releases, generated-text detection, and bias disclosure, especially for distinguishing subjective credibility, technical feasibility of misuse, and observed misuse incidents.

## Evidence and limitations

Credibility scores do not measure factual accuracy; detection performance depends on sampling methods and OpenAI deemed it insufficient to use independently. Absence of strong misuse evidence does not mean no misuse exists, and internal bias probing was not comprehensive.

[Source](https://openai.com/index/gpt-2-1-5b-release)
