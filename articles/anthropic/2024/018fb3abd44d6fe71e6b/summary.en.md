---
article_id: 018fb3abd44d6fe71e6b
source_content_hash: 73ece3665054246083be305bbc87bf3c57577d18175d5f167c77e24e0411bc46
source_summary_hash: b3107b055fc804812e09c15daa8fc1894181c551359307befa97a43d1120bb51
generated_at: '2026-11-13T10:56:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We had more success with methods that involve classification and modification
  of the prompt
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:14+00:00'
  input_hash: f88c58b1922dd8853243acb23949b8cc16d5424d37a24a22299b585935e7bafe
---

# Many-shot Jailbreaking

Research found that placing many fictional unsafe Q&A demonstrations in a single prompt can cause models to bypass safety training, with effectiveness increasing as the number of demonstrations grows. The authors observed this scaling follows a power-law pattern similar to normal in-context learning, and reported that refusal fine-tuning only delays the attack's success. Classification and modification of inputs reduced success rates from 61% to 2% in one test case, though variant attacks and usability tradeoffs still need study.

## Practical use

Reminds long-context products to include demonstration count, input length, and combined attacks in safety testing, and serves as a reference for evaluating input-side defenses.

## Evidence and limitations

Success rates from a single mitigation case cannot be generalized to all models or attacks; in-context learning is only an explanatory clue, and the article does not prove these defenses fully eliminate the vulnerability.

[Source](https://www.anthropic.com/research/many-shot-jailbreaking)
