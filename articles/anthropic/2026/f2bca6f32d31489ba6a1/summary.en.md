---
article_id: f2bca6f32d31489ba6a1
source_content_hash: 33fe49ee960361a2f208531852a746b0e4dcf682c61c908bec69445c67ef3656
source_summary_hash: ca0f9e69bc7fe43b7ce08f38ad06f09c5f3b68078a975b3e63ed33474998e5f7
generated_at: '2026-12-13T13:06:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: matches the performance of training on golden labels and outperforms
  training on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:08+00:00'
  input_hash: b7ec24eb727aeb45c220991cc7d1729f67d7b4c071fd5dd000d87acb82e45ee9
---

# ICM: Unsupervised Elicitation of Language Models (Technical Report)

The report proposes Internal Coherence Maximization (ICM), an unsupervised fine-tuning algorithm that auto-generates labels for pretrained models; the scoring function combines mutual predictability and logical consistency among labels, maximized approximately via a simulated-annealing-inspired search. On three classification tasks (TruthfulQA, GSM8K-verification, Alpaca) using Llama 3 (8B for GSM8K, 70B otherwise), ICM nearly matches golden-label training and exceeds training on crowdsourced human labels; on tasks where the model outperforms humans, such as predicting author gender, ICM reaches ~80% accuracy versus 60% for human labels. The report also trains an unsupervised reward model with ICM and then applies RL to train a Claude 4 Sonnet assistant, which on RewardBench scores on par with a production assistant trained on human labels (higher on chat and safety, lower on math and coding), with faster RL learning (~2.5x on Chat and Chat-Hard). Ablations show label quality beats random-perturbed labels of equal accuracy, and the algorithm is fairly robust to worst-case initializations.

## Practical use

Shows how model internal representations can generate training labels when human annotation is unavailable, useful for assessing the feasibility and applicability conditions of unsupervised alignment. The report's scalable variants (replacing in-context learning with fine-tuning, per-fold parallel labeling) offer a reference for running similar pipelines on large-scale production data.

## Evidence and limitations

ICM can only elicit concepts already 'salient' in the pretrained model — it approaches random on a deliberately constructed poetry-preference task — and may underperform high-quality human labels on clear tasks like math reasoning (as seen on Claude 4 Sonnet's Chat-hard and Math-debiased splits). Llama's pretraining corpus is inaccessible so data contamination cannot be directly ruled out (only indirect evidence is given), and RewardBench scores were assigned by a Claude 4 Opus production reward model, making them model self-evaluation.

[Source](https://arxiv.org/pdf/2506.10139)
