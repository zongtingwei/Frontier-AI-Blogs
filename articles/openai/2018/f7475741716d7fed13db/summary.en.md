---
article_id: f7475741716d7fed13db
source_content_hash: e248c983109c680b224757ca62328beecf030e0b71472cef22b3b5b426ce6dba
source_summary_hash: f4d1d41e4a9f5b8ca411e583eb1b126953bd9ee1d03ff93735af798cc7a8e86f
generated_at: '2026-11-13T10:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The human team won game three after the audience adversarially selected
  Five’s heroes.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: 7a87a8731cc2726a27eda50d58ef3b8b0847c406b87053286e377e9fa1cba52d
---

# OpenAI Five Benchmark: Results

The article reports that OpenAI Five won the first two games against a team of 99.95th-percentile Dota players at the Benchmark, but lost the third after the audience adversarially picked unfavorable lineups for it. The system used win-probability predictions and tree search to select lineups and showed predictions of variables such as future positions; the article also describes tooling for retraining network parameters across six major revisions, allowing continued development without full retraining from scratch each time.

## Practical use

An engineering case for competitive evaluation of multi-agent systems, visualizing internal predictions, and inheriting parameters after network architecture changes; it also shows how lineup conditions affected match outcomes.

## Evidence and limitations

Results come from specific opponents and a limited number of games. The model's output win probabilities were not demonstrated in the article to be calibrated to true win rates, and transfer of its capabilities to real-world complex tasks was not validated.

[Source](https://openai.com/index/openai-five-benchmark-results)
