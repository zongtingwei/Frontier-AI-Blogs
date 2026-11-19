---
article_id: 9d6af6cae33a93b6249b
source_content_hash: fb5edb76a563d151bf4d97a79460b2b5929ac609f37f6b240001990caf3a5ec5
source_summary_hash: e39fa07d22ba1eb2daa367b13e8cfd2390e22c7b32a64fa48b8b40bec03a954b
generated_at: '2026-11-19T05:33:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: FunSearch (short for searching in the function space) combines a pre-trained
  (frozen) Large Lan-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:17+00:00'
  input_hash: 06fa6b17c94c1acdd9c4fc1d8d0e2949a6849c505e47da1415befc39e027a773
---

# Mathematical discoveries from program search with large language models

FunSearch is an evolutionary program search method that combines a frozen, unfine-tuned pre-trained LLM (by default PaLM2-based Codey) with an automated evaluator. The system evolves only key functions within program skeletons (e.g., a priority function), uses best-shot prompting with k=2 sampled programs per prompt, maintains diversity via an islands model database, and runs distributedly (~15 samplers, 150 CPU evaluators, roughly 10^6 total samples). In extremal combinatorics, on the cap set problem it found a larger cap set of size 512 in dimension n=8; by interpreting the discovery as an I(12,7) symmetric admissible set and then searching for symmetric sets, it obtained I(15,10) and a partial A(24,17) (size 237984), raising the cap set capacity lower bound from 2.2180 to 2.2202, the largest improvement in 20 years. It also discovered online bin-packing heuristics outperforming first fit and best fit (exceeding the lower bound by only 0.32% on Weibull 10k), with appendix results reporting new lower bounds for Shannon capacity of circulant graphs and the corners problem.

## Practical use

Shows the concrete system design of LLM plus evolutionary search (skeleton isolation, islands model, best-shot prompting, distributed deployment) and its actual results on open math problems and algorithm design; the discovered programs, ablations, and statistical robustness analyses can be used to reproduce similar program-search pipelines or study symmetry clues in combinatorial constructions.

## Evidence and limitations

The method requires problems with efficient evaluators, rich scoring signals, and available skeletons; problems like theorem-proof generation that lack rich scoring signals are out of scope. Results are stochastic: the n=8 size-512 cap set appeared in only about 4 of 140 runs, some problems need repeated runs; estimated cost is ~$800–1400 and 250–500 kWh per run (Google Cloud-based estimates); bin-packing results are based on OR-Library and Weibull simulated data, not validated in real production environments.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/Mathematical-discoveries-from-program-search-with-large-language-models.pdf)
