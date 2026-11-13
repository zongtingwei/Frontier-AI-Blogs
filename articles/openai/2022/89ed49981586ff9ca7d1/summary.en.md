---
article_id: 89ed49981586ff9ca7d1
source_content_hash: d827b4e6659a6958a68f1a4ed82d8fe0b262383f4e00a8fac18b75c0806c35ae
source_summary_hash: 184a2262614d6b4b449b835e7b74eedb7829b6d8bf1a711a3a4f3bbf8f3db01e
generated_at: '2026-11-13T10:50:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We iteratively search for new proofs and re-train our neural network
  on the newly discovered proofs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: c57386ce6ec2ff7763e34fd3f58974b9ee9d9c85520d9a1c18284166cb5a45aa
---

# Solving (some) formal math olympiad problems

The article describes a neural theorem prover for Lean that uses language models to generate proof steps and adds newly discovered proofs to training data. Its 'statement curriculum learning' involves manually collecting problems of varying difficulty without attached proofs; after eight search-and-retrain rounds, OpenAI reports miniF2F performance improved from the previous best of 29.3% to 41.2%, plus solving some AMC12 and AIME problems and two problems adapted from IMO problems.

## Practical use

Offers a methodological reference for automatic reasoning research combining formal-system verification, language-model search, and difficulty-stratified training data.

## Evidence and limitations

The results apply to formalized statements and specified benchmarks, not automatic understanding and solving of arbitrary natural-language competition problems; the authors state they only occasionally solve the hardest problems, far below the level of strong human competitors.

[Source](https://openai.com/index/formal-math)
