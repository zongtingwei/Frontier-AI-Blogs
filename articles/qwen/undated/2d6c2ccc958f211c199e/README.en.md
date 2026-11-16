# OFA: Unifying Architectures, Tasks, and Modalities Through a Simple Sequence-to-Sequence Learning Framework

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/d06504e087798fe26d48b231a9054c961500d307bc74265937998daf7396d52e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

OFA is a task-agnostic, modality-agnostic multimodal pretraining framework that unifies vision-language, vision, and language tasks (8 pretraining tasks including grounding, captioning, VQA, detection, infilling) under a single seq2seq paradigm with instruction learning, requiring no task-specific layers downstream. Built on a Transformer encoder-decoder with a unified vocabulary of BPE subwords, VQGAN image codes, and discretized position tokens, it ships in 5 sizes from 33M to 930M parameters and uses only ~20M public image-text pairs plus public image and text data. Reported results include VQAv2 test-std 82.0, SNLI-VE test 91.2, MSCOCO CIDEr 154.9 (claimed #1 on the leaderboard as of May 31, 2022), SOTA on RefCOCO/RefCOCO+/RefCOCOg, text-to-image FID 10.5 / IS 31.1 beating DALLE, CogView, and NÜWA, GLUE performance on par with RoBERTa/DeBERTa, competitive Gigaword summarization and ImageNet-1K accuracy (85.6 Top-1 for OFA Large), plus zero-shot inference, grounded QA, and ablations showing region-prediction tasks aid fine-grained alignment.

## Practical use

Shows how a unified seq2seq + instruction paradigm covers image understanding, generation, and language tasks in one model. The report details model sizes, pretraining data composition, per-task hyperparameters, and Trie-constrained decoding, useful for reproducing unified multimodal models, designing multi-task pretraining recipes, or studying SOTA results at the 20M-pair data scale.

## Evidence and limitations

Results date to the report's release (arXiv 2202.03052, 2022); the model and code were public then but later ecosystem changes are not covered. Pretraining used only 20M image-text pairs, zero-shot sentence-pair classification is below 60% accuracy, performance is highly sensitive to hand-crafted instruction templates, single-modality results are comparable rather than superior to dedicated SOTA, text-to-image relies on VQGAN decoding and CLIP-filtered sampling (and GLIDE comparisons used only the base-size public model), and ablations used a Base model trained 250k steps so may not extrapolate to the largest size.

[Source](https://arxiv.org/pdf/2202.03052)
