---
article_id: 6c5ade233b3666fde04b
source_content_hash: 0600b90fba8fed9ae1f46233188fdd8d2925275c5d56051b27861d0375776b63
source_summary_hash: acbd8d9d4ab7da2ccc3ad27cc768adda47a69fc82380c7b3d63b9c4bd50ad287
generated_at: '2026-11-13T10:45:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: BioMysteryBench consists of 99 questions from various fields of bioinformatics,
  written by domain experts.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: e396c954a5ce3e152dd6c973217aaa62fdc9a68ecb46bdfa32c5183986578451
---

# Evaluating Claude's bioinformatics research capabilities with BioMysteryBench

The article introduces BioMysteryBench, built from real biological data with 99 tasks having verifiable answers, allowing models to install tools and access specified databases, and scored on final answers rather than analysis paths. The benchmark includes 76 tasks solved by at least one expert and 23 hard tasks unsolved by an expert panel; Anthropic reports Claude Mythos Preview achieved a 30% solve rate on the latter. Analysis notes the model combines existing knowledge with cross-validation across multiple methods, but prior knowledge can also cause misjudgments.

## Practical use

Offers a reference for evaluating bioinformatics agents: use answers confirmed by objective metadata or experiments, require verification notebooks, and allow different analysis methods to reach the same conclusion.

## Evidence and limitations

This is a computational-task benchmark; experiments or clinical findings serve to determine answers, not to show the model conducted new wet-lab or clinical validation. The expert panel's failure to solve tasks does not mean no human can, and a verification notebook does not guarantee the task can be solved from scratch.

[Source](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
