---
article_id: 05da11cc5948ac57b3c4
source_content_hash: 4bc87edf1aed72a1a210191ea0e55756e3f166c49449d6c46873246912ad3943
source_summary_hash: 5d0cd37204eac881bfce76db5303c004116937e0481c2dffe337df727aa75052
generated_at: '2026-11-13T15:32:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: an active learning pipeline to capture rare events
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: d0535630b93347919e37cf7a75047798ecc8b87e1f55ef1e3e4b6af22fa7886e
---

# OpenAI’s Technical Report on Undesired Content Detection: A Holistic Approach to Real-World Content Moderation

The report describes OpenAI’s approach to building a real-world content moderation classifier with eight prediction categories covering sexual content, hate, violence, self-harm, harassment, and severe subcategories such as S3, H2, and V2; it combines taxonomy and annotation-instruction design, annotation quality audits using per-category F1 scores, three-stage active learning through random, threshold, and uncertainty sampling, and synthetic data generated with zero-shot and few-shot GPT-3 prompts. The model is a lightweight Transformer decoder whose output layer is replaced with eight independent MLP heads, fine-tuned from a pretrained GPT model with a learning rate of 0.05 and a batch size of 256. Experiments show that active learning captured roughly ten times or more violating examples than random sampling, including 22.3 times as many for H2, with performance gains reaching tenfold for some categories; adding 69k curated synthetic examples raised hate-content AUPRC from 0.417 to 0.551, WDAT domain-adversarial training raised SH AUPRC from 0.063 to 0.281 when using only public data, and the model outperformed Perspective API on most test sets, while the report also discusses annotator disagreement, demographic bias, and limited non-English support.

## Practical use

The report provides a reusable engineering blueprint for production content moderation classifiers, including taxonomy design, per-category data auditing metrics, active learning sampling strategies, synthetic data for cold starts and bias mitigation, and WDAT domain adaptation. It also makes available a dataset annotated with the taxonomy and a model endpoint.

## Evidence and limitations

For privacy reasons, reported performance was evaluated on public test sets rather than actual production test data, and comparisons with Perspective API used an approximate taxonomy mapping that was not fully fair; only about 5% of training examples were non-English, with no rigorous evaluation of non-English performance. The taxonomy reflects a US-centric context, demographic biases remain unresolved, noisy synthetic data can reduce performance when sufficient high-quality data is available, and the classifier’s highly subjective judgments require careful evaluation in the intended use context.

[Source](https://arxiv.org/pdf/2208.03274)
