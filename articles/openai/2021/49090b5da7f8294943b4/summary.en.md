---
article_id: 49090b5da7f8294943b4
source_content_hash: bcd921634124af3f91ec69be2c26db1b059db112bb18933447fbf88d76114795
source_summary_hash: d39a099181549295a474dc3058e5581e9719e3d8a34434640829c150f978b294
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We crafted a values-targeted dataset of 80 text samples; each sample
  was in a question-answer format
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: a1319f2b868e8a20dce1a5c17108ab3ad16980e225630eeee3ba15ba07687f93
---

# Improving language model behavior by training on a curated dataset

The article describes fine-tuning GPT-3 models of various sizes on 80 question-answer samples written around specific value orientations, comparing against base models and control models fine-tuned on similar-sized data. OpenAI reported that human evaluation showed significantly improved adherence to target behaviors, with larger models benefiting more, and no degradation on tested downstream tasks. The study stresses that ideal behavior depends on application and social context, and setting value standards requires participation from different groups.

## Practical use

Offers a reference for small-sample behavior fine-tuning: define behavior categories, write examples, and iterate the dataset with human evaluation, toxicity scoring, and group-association analysis.

## Evidence and limitations

The experiments used English question answering and limited prompts; robustness across languages, other generation modalities, and real prompt distributions is unclear. The value categories are not exhaustive, and toxicity scoring may itself carry bias.

[Source](https://openai.com/index/improving-language-model-behavior)
