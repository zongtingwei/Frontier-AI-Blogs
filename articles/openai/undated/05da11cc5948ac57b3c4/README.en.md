# OpenAI’s Technical Report on Undesired Content Detection: A Holistic Approach to Real-World Content Moderation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/6af3d91714bf3bd57a6da678afe053bcacf6debe6b6ecb3dad97e97d3f4f8422.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report describes OpenAI’s approach to building a real-world content moderation classifier with eight prediction categories covering sexual content, hate, violence, self-harm, harassment, and severe subcategories such as S3, H2, and V2; it combines taxonomy and annotation-instruction design, annotation quality audits using per-category F1 scores, three-stage active learning through random, threshold, and uncertainty sampling, and synthetic data generated with zero-shot and few-shot GPT-3 prompts. The model is a lightweight Transformer decoder whose output layer is replaced with eight independent MLP heads, fine-tuned from a pretrained GPT model with a learning rate of 0.05 and a batch size of 256. Experiments show that active learning captured roughly ten times or more violating examples than random sampling, including 22.3 times as many for H2, with performance gains reaching tenfold for some categories; adding 69k curated synthetic examples raised hate-content AUPRC from 0.417 to 0.551, WDAT domain-adversarial training raised SH AUPRC from 0.063 to 0.281 when using only public data, and the model outperformed Perspective API on most test sets, while the report also discusses annotator disagreement, demographic bias, and limited non-English support.

## Practical use

The report provides a reusable engineering blueprint for production content moderation classifiers, including taxonomy design, per-category data auditing metrics, active learning sampling strategies, synthetic data for cold starts and bias mitigation, and WDAT domain adaptation. It also makes available a dataset annotated with the taxonomy and a model endpoint.

## Evidence and limitations

For privacy reasons, reported performance was evaluated on public test sets rather than actual production test data, and comparisons with Perspective API used an approximate taxonomy mapping that was not fully fair; only about 5% of training examples were non-English, with no rigorous evaluation of non-English performance. The taxonomy reflects a US-centric context, demographic biases remain unresolved, noisy synthetic data can reduce performance when sufficient high-quality data is available, and the classifier’s highly subjective judgments require careful evaluation in the intended use context.

[Source](https://arxiv.org/pdf/2208.03274)
