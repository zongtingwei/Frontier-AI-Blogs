---
article_id: 2d6c2ccc958f211c199e
source_content_hash: cfcba3cc5c1700f4ac719cb028ad9e3c13e52320e7374e7d23c34f0ee855b7f2
source_summary_hash: 09e44d786e4e842f817f78be6a96becaa5cf45de36ea37abc9eb605c4d4778a0
generated_at: '2026-11-16T15:52:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "OFA is pretrained on only\n                                      \
  \            20M publicly available image-text pairs"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 8dd71d89c140f071aea78f6e4e96514944e06cbc42d9e6b6982027b2adf66fb5
---

# OFA: Unifying Architectures, Tasks, and Modalities Through a Simple Sequence-to-Sequence Learning Framework

OFA is a task-agnostic, modality-agnostic multimodal pretraining framework that unifies vision-language, vision, and language tasks (8 pretraining tasks including grounding, captioning, VQA, detection, infilling) under a single seq2seq paradigm with instruction learning, requiring no task-specific layers downstream. Built on a Transformer encoder-decoder with a unified vocabulary of BPE subwords, VQGAN image codes, and discretized position tokens, it ships in 5 sizes from 33M to 930M parameters and uses only ~20M public image-text pairs plus public image and text data. Reported results include VQAv2 test-std 82.0, SNLI-VE test 91.2, MSCOCO CIDEr 154.9 (claimed #1 on the leaderboard as of May 31, 2022), SOTA on RefCOCO/RefCOCO+/RefCOCOg, text-to-image FID 10.5 / IS 31.1 beating DALLE, CogView, and NÜWA, GLUE performance on par with RoBERTa/DeBERTa, competitive Gigaword summarization and ImageNet-1K accuracy (85.6 Top-1 for OFA Large), plus zero-shot inference, grounded QA, and ablations showing region-prediction tasks aid fine-grained alignment.

## Practical use

Shows how a unified seq2seq + instruction paradigm covers image understanding, generation, and language tasks in one model. The report details model sizes, pretraining data composition, per-task hyperparameters, and Trie-constrained decoding, useful for reproducing unified multimodal models, designing multi-task pretraining recipes, or studying SOTA results at the 20M-pair data scale.

## Evidence and limitations

Results date to the report's release (arXiv 2202.03052, 2022); the model and code were public then but later ecosystem changes are not covered. Pretraining used only 20M image-text pairs, zero-shot sentence-pair classification is below 60% accuracy, performance is highly sensitive to hand-crafted instruction templates, single-modality results are comparable rather than superior to dedicated SOTA, text-to-image relies on VQGAN decoding and CLIP-filtered sampling (and GLIDE comparisons used only the base-size public model), and ablations used a Base model trained 250k steps so may not extrapolate to the largest size.

[Source](https://arxiv.org/pdf/2202.03052)
