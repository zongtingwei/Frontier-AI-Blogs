---
article_id: 1121dd89733eaf1cf946
source_content_hash: 41af4433f49f89c9e10efbd35807cdd3ac6143378c07648237cf76650690c0ec
source_summary_hash: 8ecedfaaf1788d49693d3e4ffbc88a12bea033fd806662f09611e03f34d414df
generated_at: '2026-11-16T11:11:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: FunSearch works by pairing a pre-trained LLM, whose goal is to provide
  creative solutions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:56+00:00'
  input_hash: 1d904b54e9c30468578370d2e380acb8b4eafb7ad2a9ed2b5c3cb2e42db06b8b
---

# FunSearch Uses Large Language Models to Search for Mathematical Discoveries and Algorithms

FunSearch combines a pretrained LLM that generates code with an automated evaluator in an evolutionary loop, retaining high-scoring, concise, interpretable programs while guarding against hallucinations. In some cap set settings it found the largest sets known at the time, described in the blog as the largest increase in 20 years; for online bin packing, its tailored heuristics used fewer bins than established methods. A December 2024 arXiv report also explored humans writing a solution backbone while an LLM evolved its steering function, and mentioned Gemini 1.5 Flash and Bayesian optimization applications.

## Practical use

It is applicable to mathematical and combinatorial problems with automatic scoring and a need for inspectable programs, and offers a concrete human–AI division of labor for developing heuristics.

## Evidence and limitations

The results concern the problems and settings reported in the blog, while industrial deployment benefits remain prospective. The competitive-programming update is an arXiv report, and approximate-solver performance cannot be generalized to guaranteed discoveries across science and engineering.

[Source](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models)
