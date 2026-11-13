---
article_id: 9392d88cb27341fba1c0
source_content_hash: 15591eefa3a3f2ff672855126957f1760023404fb47205044c1a94d76f597377
source_summary_hash: 1bea98ce33f3ef17f591454b3dc4c8d93987bc2c887c6178013fe2b475d6de45
generated_at: '2026-11-13T15:45:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we split documents into three pieces at random
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: e102d3f336a54fc91558964a8898e8bbf16b1b8eea116497ad327e37f55fed3d
---

# FIM: Efficiently Training Language Models to Fill in the Middle

The report teaches causal decoders to fill in the middle by randomly splitting documents into a prefix, middle, and suffix, moving the middle to the end with separator tokens, and mixing these examples with ordinary autoregressive data while retaining prediction losses on every segment and requiring no architectural change; it compares eight model sizes from 50 million to 6.9 billion parameters separately on natural language and code, training each main experiment on 100 billion tokens and finding that a 50% FIM rate preserves standard test losses and downstream benchmark performance within error margins of the baseline. HumanEval-derived single-line, multiline, and random-span infilling tests show benefits from applying the transformation after context chunking, randomly splitting at the character level, and jointly training prefix–suffix–middle (PSM) and suffix–prefix–middle (SPM) orderings; rates up to 90% show no clear decline in standard capabilities, whereas 100% worsens autoregressive loss, and perplexity changes fail to fully reflect gains in generation pass rates. Across 16 fine-tuning experiments on an existing 1.4-billion-parameter model, only the combination of 50 billion additional training tokens, a 90% FIM rate, and the original pretraining learning rate matched the joint-pretraining baseline, but these findings are confined to the tested tasks, and natural-language infilling still exhibits poor joins, difficulty stopping, and repetitive generation.

## Practical use

The report provides training guidance for code assistants that complete functions, imports, and docstrings, including 50%–90% data-transformation rates, character-level spans, and joint PSM/SPM training. It also presents unit-test-based infilling evaluation to detect practical generation differences that perplexity alone may miss.

## Evidence and limitations

The study covers only a single infilling location, with quantitative correctness evaluation mainly based on HumanEval-derived Python tasks, so it does not establish loss-free performance across all natural-language tasks or model sizes; the fixed training budget may undertrain the largest models. Fine-tuning cost findings depend on the specific model and hyperparameter range, InCoder comparisons use its reported results rather than reevaluation in a shared framework, and prompt constraints and end-marker-aware sampling do not fully eliminate generation failures.

[Source](https://arxiv.org/pdf/2207.14255)
