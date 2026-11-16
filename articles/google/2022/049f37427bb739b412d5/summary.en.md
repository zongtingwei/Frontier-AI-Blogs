---
article_id: 049f37427bb739b412d5
source_content_hash: 8b7e1cda1284b29c0c2183ff7422907a55cef5e8995fb480907fe990ef40b7ce
source_summary_hash: 034db3e024051c45a77a0be68d6d7b0751f21a6360841d6d91c14eabe016d4cc
generated_at: '2026-11-16T11:05:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AlphaCode achieved an estimated rank within the top 54% of participants
  in programming competitions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:03+00:00'
  input_hash: 4194ffd9ac484138a550c28ede31bd090567535893e74a4f59f2e1ab731ed6ea
---

# Competitive Programming with AlphaCode

The blog introduces AlphaCode, which uses transformer-based language models to generate massive numbers of C++ and Python programs, then filters, clusters, and reranks them down to 10 candidate submissions. In simulated evaluation on 10 recent Codeforces contests newer than its training data, AlphaCode performed at about the median competitor level, with an estimated rank within the top 54%. The paper was published in Science, and the competitive programming dataset was released on GitHub.

## Practical use

Understand the capability boundaries of AI code generation on tasks requiring algorithm design and logical reasoning, and the technical approach of massive sampling plus filtering; the open dataset supports code generation research.

## Evidence and limitations

The result is an estimated rank from simulated participation, not a competition win; performance reflects 2022 evaluation, and the blog notes a gap with human creative problem solving.

[Source](https://deepmind.google/blog/competitive-programming-with-alphacode)
