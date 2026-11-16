---
article_id: a52e9d71e445a46231be
source_content_hash: 266c4b6fe8a98fc7e653d2c5d079aa767141ffd0791cb3be39ad4baa2985d7c2
source_summary_hash: 8b17a4824fe72ae78b29c865a0ceba265ccbeb8193682e643b9c750e2c5485a0
generated_at: '2026-11-16T06:35:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: By the end of this effort, we produced 354 binders against 14 of 15
  targets
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:49+00:00'
  input_hash: edc06cef94f1c6b2ba0dac9c3973a8d56a05896d1fb81cd2963fb1869db72a8c
---

# Claude orchestrates protein binder design and analyzes analytical chemistry data

Anthropic reports that Mythos Preview and Opus 4.8 autonomously called specialized protein design and folding models, submitting 1,320 designs for wet-lab testing at an external laboratory and yielding 354 binders against 14 of 15 targets, with hit rates of 22.6%–35.1% across experimental settings. In a separate experiment on a routine quality-control sample, Opus 5 analyzed raw NMR and LC-MS files in 23 and 19 minutes, respectively; per-peak hydrogen counts differed from the laboratory results by no more than 0.08, and its purity result was 96.4%, compared with the laboratory’s 96.33%.

## Practical use

The released prompts and computational, in vivo, and in vitro experimental data can inform research on binder design workflows. The chemistry case demonstrates concrete steps for decoding raw instrument files, quantifying spectral peaks, checking results, and reusing analysis code.

## Evidence and limitations

Protein design required substantial GPU resources and specialized models, produced no confirmed binder for the MBP target, and still requires planned further characterization of hit rates and affinities; comparisons with previous campaigns were not human-versus-AI comparisons under matched conditions, and wet-lab binding does not establish drug efficacy or clinical benefit. The chemistry results cover only one quality-control sample, and differences in report delivery times cannot be directly interpreted as differences in hands-on human analysis time.

[Source](https://www.anthropic.com/research/Claude-accelerates-protein-design)
