---
article_id: 575cb0a6069ca3a88e32
source_content_hash: ecc1073d683bb7193525e0db8864d922ae96f4745d27a0c52704962dbdc7f3b5
source_summary_hash: bf234939b18aae2b05efb8232a7a079303df198b849c1f4b319ce6055687c03d
generated_at: '2026-12-23T01:40:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: when people get help from CriticGPT to review ChatGPT code they outperform
  those without help 60% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:46+00:00'
  input_hash: e9f30045aa7e7886e958b588e0d274a8d9481f3ff5f972f8b0ca767661556b13
---

# Finding GPT-4's mistakes with GPT-4

The blog introduces CriticGPT, a GPT-4-based model trained to write critiques of ChatGPT's code outputs, helping RLHF human trainers spot errors. Trainers manually inserted bugs into ChatGPT code and wrote demonstration critiques, which were used to train the model with RLHF. In experiments, critiques written by humans with CriticGPT were preferred by a second trainer over 60% of the time, and on naturally occurring errors, CriticGPT's critiques beat ChatGPT's critiques in 63% of cases.

## Practical use

It shows how critique models can assist humans in reviewing AI outputs, with a reusable data-construction approach (manually inserted errors plus written demonstration critiques) and test-time search to tune the precision-recall tradeoff between hallucinations and error detection, useful for designing RLHF labeling aids.

## Evidence and limitations

The model was trained only on ChatGPT's shorter responses at the time and does not yet cover long, complex tasks; CriticGPT still hallucinates errors, which can cause trainer mislabeling. The work focuses on errors identifiable at a single point, not those spread across multiple locations, and extremely complex tasks may remain beyond correct evaluation even for model-assisted experts.

[Source](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4)
