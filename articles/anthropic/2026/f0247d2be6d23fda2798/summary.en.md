---
article_id: f0247d2be6d23fda2798
source_content_hash: 835b5b6c4b855b15d76f4c35216eaec9c1cef2ba68fd7a3afe737ed288f2efa8
source_summary_hash: f0d6033569e602b0e15fd4fddd2051ba019d86f885e310e903913d6db08b7fba
generated_at: '2026-11-13T10:42:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Dreaming gives Claude a way to test its notes against the original
  transcripts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: ef769556e54af670328dc9d915e94193edd2f127b360b82a2d17430963353971
---

# The components of agent memory

The article breaks down cross-session agent memory into logs, memory notes, knowledge representations, and injected context, and introduces an offline curation process called dreaming that revisits records, corrects errors, and maintains a knowledge wiki. Database Q&A and game evaluations showed memory gains depend on the model's ability to filter important information and verify rules, while fixed recording rules sometimes hurt performance. In an internal document evaluation, wiki plus search reached up to 61% rubric coverage versus 53% for search alone; cross-document integration tasks benefited more, while simple retrieval showed no clear improvement.

## Practical use

It gives architecture and evaluation guidance for long-running agents: keep traceable logs, separate verified rules from guesses, limit injected context size, organize knowledge by task needs, and avoid concurrent writes overwriting each other.

## Evidence and limitations

The evidence comes from specific benchmarks, internal documents, and game cases, and some model comparisons in the games were observed only once, so they cannot establish general causal effects of memory design. Offline curation costs extra compute and can introduce redundancy, omissions, or errors, and the best update frequency and maintenance costs remain unexplored.

[Source](https://www.anthropic.com/research/components-of-agent-memory)
