---
article_id: e0a6a2885ecc52224784
source_content_hash: 7725900cf5b49a505d8698959e03fd484e9a87a1a00d17b9dcaa255a93bb0884
source_summary_hash: 65df56b9dbe5706d87b0a8b4bb237f236b3734a91d5817f682dd6a8c583da602
generated_at: '2026-11-13T15:45:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We found that calibration tends to improve with model size/capability
  and with additional few-shot examples.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: bfe5cdc7b53503881167082b152d5684889d339916a19cad84f57828345e45e5
---

# How Well Do Language Models Know What They Know? A Report on Confidence Calibration and Self-Evaluation

The report examines whether language models with 800 million to 52 billion parameters can judge answer correctness and predict their own performance on multiple-choice benchmarks including BIG Bench and MMLU, factual question answering, text completion, mathematics, and code generation, using calibration error, AUROC, and Brier scores; explicitly displaying letter-labeled options, increasing model size, and providing few-shot examples generally improved calibration, while adding 'none of the above' reduced accuracy and calibration. After generating an answer, models were asked for its probability of being correct, P(True): showing five candidate answers to the same question particularly helped short-answer tasks, few-shot examples further improved calibration, and retaining answers with P(True)>0.5 increased accuracy on the retained subset; separately, 30 samples per question at temperature 1 supplied training targets for an additional value head and the full model to predict P(IK), the probability of answering correctly before seeing a specific answer. A 52-billion-parameter classifier trained only on TriviaQA showed some cross-task discrimination but achieved AUROC of 0.606 and a Brier score of 0.431 on LAMBADA, improving to 0.853 and 0.108 after training on four task types; relevant material and correct mathematical hints generally increased predicted confidence, but incorrect hints could still mislead the model, supporting limited self-evaluation rather than universally reliable self-knowledge.

## Practical use

The report provides a reference for answer filtering, predicting confidence before answering, and cross-domain calibration experiments by separately evaluating answer-specific P(True) and question-level P(IK). Combining AUROC, calibration error, and conditional accuracy helps avoid equating the ability to distinguish correct answers with trustworthy probability estimates.

## Evidence and limitations

The evidence primarily concerns pretrained models available at the time and a limited set of benchmarks, so it does not directly extend to long-form open-ended dialogue or other fine-tuned models; few-shot examples came from the evaluation distribution, and calibration was substantially weaker across distributions. P(IK) labels represent empirical accuracy under specific sampling conditions and may include lucky guesses, low Brier scores can arise from trivial low-probability predictions when most answers are wrong, and the report neither resolves deliberate deception nor distinguishes objective truth from claims in human-written text.

[Source](https://arxiv.org/pdf/2207.05221)
