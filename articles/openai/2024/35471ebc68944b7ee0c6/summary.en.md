---
article_id: 35471ebc68944b7ee0c6
source_content_hash: a1f9a7b9200322dbc51dcc0237f279d1f21b25b85c731c34335bca60c1400220
source_summary_hash: 2550c8572d4e2415e28d75dd30fe9a449a5f8821608db1085b449d900dbd7938
generated_at: '2026-11-13T10:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: this study examines first-person fairness, or how biases affect users
  directly in ChatGPT.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 15019dc9d1f684b55ce645ae1a94e7e5807d95a30231feda2ecd9b88a09694c1
---

# Evaluating Fairness in ChatGPT

The study examines whether ChatGPT produces responses differing in harmful stereotypes when only the user's name is changed in an identical request, and uses GPT-4o as a research assistant to analyze large volumes of conversations, reducing researchers' exposure to raw chats. OpenAI reports overall response quality is similar across name groups, with about 0.1% of total cases showing differences the model judged as harmful stereotypes; longer open-ended generations are more prone to such issues, and name differences do not necessarily imply harmful bias.

## Practical use

Provides a first-person fairness evaluation method oriented to the direct user experience; the paired-request, quality-comparison, and model-assisted scoring designs are worth referencing.

## Evidence and limitations

Coverage is mainly English, common US names with binary gender associations, and four racial/ethnic groups; model scoring shows low human agreement for racial and ethnic stereotypes and does not represent all identities and cultural contexts.

[Source](https://openai.com/index/evaluating-fairness-in-chatgpt)
