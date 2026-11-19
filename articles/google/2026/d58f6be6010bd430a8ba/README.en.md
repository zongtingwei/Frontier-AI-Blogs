# EmbeddingGemma 2: Unified and Efficient Multimodal Representations

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/4f1e6516b8a5e496b1ea7814e035d920a70c212e5aa8bf9146cd17c55db3cf20.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-09

EmbeddingGemma 2 is a 744M-parameter open multimodal embedding model mapping text, images, video, audio, and interleaved combinations into one embedding space. It uses a 271M bidirectional transformer backbone with a 167M ViT visual encoder and a frozen 305M USM-based conformer audio encoder, loadable per modality (text 271M, vision-language 439M, audio-language 577M). Training runs in three stages (text pre-finetuning ~300B tokens, multimodal pre-finetuning ~2T tokens with distillation, multimodal finetuning ~600B tokens with contrastive loss, spread-out regularization, and Matryoshka learning supporting 768/512/256/128-dim truncation), with checkpoint averaging and int4 QAT checkpoints. Reported results include MTEB(Code) Mean(Task) 78.7, MMEB-v2 total 59.0 (smallest-parameter model), MIEB(lite) 60.2, and native-audio MSEB(Retrieval) 69.54 versus 57.59 via ASR; under Q4_C quantization, peak inference memory on a Pixel 11 Pro is 191MB for text and 567MB for full multimodal.

## Practical use

Developers deploying multimodal retrieval, classification, clustering, or RAG on constrained or on-device settings can pick quantized checkpoints, truncated dimensions, visual token budgets (70–1120), and per-modality encoders to balance quality and cost. Ablations (simpler PLE helps, contrastive finetuning beats continued distillation, training the visual encoder beats freezing, native audio beats ASR) directly inform multimodal embedding training design, and per-task benchmark scores aid model selection.

## Evidence and limitations

All quality claims are self-reported benchmark results with differing parameter thresholds per benchmark (e.g., under 1B for MTEB, under 2B for MMEB-v2), excluding models with over 25% training-data contamination; ablations used intermediate recipes whose scores may not match the final model. Video performance can drop beyond a 280 token budget (though visual-document tasks benefit from more), some zero-shot paralinguistic audio tasks are weak (e.g., VoxPopuliGenderClustering 0.40), and there is no independent third-party verification.

[Source](https://arxiv.org/pdf/2610.37364)
