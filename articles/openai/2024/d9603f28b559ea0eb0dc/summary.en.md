---
article_id: d9603f28b559ea0eb0dc
source_content_hash: 0b046a5c09f17d62dc75faeb29010850a487cfffab8e155c10989d57412aa39a
source_summary_hash: b7e73193ab3ccbf64462d7ed40ba1f7fb3bfab87b0dd82c40200ba86a64f95ab
generated_at: '2026-11-13T10:56:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Zelma provides its logic to help you quickly verify its answers.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:09+00:00'
  input_hash: 566e78d47ae2940afb75bd38398765e08fad2203e114d352ccc969934216e598
---

# Zelma: Using GPT-4 to Lower the Barrier to Querying Education Data

Zelma is an education data assistant. The team first collected and uniformly cleaned scattered US student assessment data, then used GPT-4 function calling to select display fields and charts. The system combines question completion with retrieval of verified chart examples to guide users toward questions the data can answer, and it shows the SQL, plain-language explanations, and context on assessment changes. Its case shows that natural-language querying can support district and group comparisons, but cross-year comparisons must account for changes in assessment standards.

## Practical use

Offers a concrete design reference for public data Q&A products: govern the data first, then constrain the query scope, while disclosing the query logic and context affecting comparability.

## Evidence and limitations

Coverage is limited to the education data the system collected. Assessment scores alone cannot explain the causes of learning differences, and the article's claims about convenience and time savings are not an empirical evaluation of educational outcomes.

[Source](https://openai.com/index/zelma)
