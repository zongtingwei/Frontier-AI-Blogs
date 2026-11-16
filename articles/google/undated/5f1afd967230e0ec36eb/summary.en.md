---
article_id: 5f1afd967230e0ec36eb
source_content_hash: d1f5a1321972f713721e184846f9516695fd543bdf7678abd8ce188c720c1203
source_summary_hash: 650daf32ed0eb1c841a60c7eb80df7678c7465ea9d55903ea3b44c5fc620f795
generated_at: '2026-11-16T15:51:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'developed a search algorithm that found a

  procedure to multiply two 4 × 4 complex-valued matrices using 48 scalar multiplications'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 6aeca5009c772b8cee0ec4e2c9ca55084895ecca4833c043bd8afaafb408b40e
---

# AlphaEvolve: A coding agent for scientific and algorithmic discovery

AlphaEvolve is a coding agent that combines frontier LLMs (a mix of Gemini 2.0 Flash and Pro) with evolutionary computation. Users mark code with EVOLVE-BLOCK tags and provide an automatic evaluation function; the system runs an asynchronous evolutionary loop of prompt sampling, LLM-generated diffs, execution-based evaluation, and a program database (inspired by MAP-Elites and island models). The report claims improvements in best-known ranks for 14 matrix multiplication tensor decomposition targets, including multiplying 4×4 complex matrices with 48 scalar multiplications (the first improvement over Strassen's 1969 49-multiplication algorithm in 56 years); on 50+ open math problems, roughly 75% of cases reproduced best-known constructions and about 20% found verifiably better ones, such as raising the 11-dimensional kissing number lower bound from 592 to 593 and improving bounds on the Erdős minimum overlap problem. Engineering applications reported include: a Borg datacenter scheduling heuristic that continuously recovers about 0.7% of fleet compute resources on average; tiling heuristics for Gemini training matrix-multiplication kernels yielding an average 23% kernel speedup and about 1% training time reduction; simplification of TPU arithmetic circuit Verilog (removing redundant bits); and direct optimization of XLA-generated FlashAttention intermediate representations, with 32% kernel speedup and 15% speedup in pre/post-processing. Ablation studies show the evolutionary mechanism, contextual prompting, full-file evolution, meta prompts, and strong LLMs each contribute significantly.

## Practical use

Useful for readers who want to reproduce or adapt evolutionary LLM code search: the report specifies the task API (evaluate function and evolution-block annotation), diff output format, evaluation cascades/LLM feedback/parallel evaluation mechanisms, and ablation findings that can inform automated algorithm-improvement pipelines. The math results include constructions and verification code in Google Colab, allowing direct checking of the matrix decompositions and geometric constructions.

## Evidence and limitations

The method only applies to problems where an automatic evaluator can be designed; domains relying on human experiments are out of scope. Engineering gains are Google self-reported, with scheduling and kernel speedups based on its specific infrastructure and workloads and thus not necessarily transferable; 2 of the 14 matrix multiplication targets (e.g., ⟨4,4,9⟩ and ⟨6,6,6⟩) did not reach the optimum, larger matrix sizes hit memory limits; math constructions are mostly small improvements on known bounds, some of which (e.g., uncertainty inequality constants) were later surpassed by finer methods; kernel speedups and training time reductions are official measurements without independent third-party verification.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/AlphaEvolve.pdf)
