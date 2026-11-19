---
article_id: d58f6be6010bd430a8ba
source_content_hash: cc43932582a1f3b4c0c9eed2cb51cbc2d92ebbad5f97621f76bf7076ca90f566
source_summary_hash: c4872e58a645de2604214d163908f3e7fc89977186dd8f1e3e71b337f0acfada
generated_at: '2026-11-19T05:33:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a 744M-parameter general-purpose multimodal embedding model that maps
  text, images, video, and audio
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:21+00:00'
  input_hash: 1103c138e4742f9140fefe0f580da100235733c124bcea05704403941dcad5df
---

# EmbeddingGemma 2: Unified and Efficient Multimodal Representations

EmbeddingGemma 2 is a 744M-parameter open multimodal embedding model mapping text, images, video, audio, and interleaved combinations into one embedding space. It uses a 271M bidirectional transformer backbone with a 167M ViT visual encoder and a frozen 305M USM-based conformer audio encoder, loadable per modality (text 271M, vision-language 439M, audio-language 577M). Training runs in three stages (text pre-finetuning ~300B tokens, multimodal pre-finetuning ~2T tokens with distillation, multimodal finetuning ~600B tokens with contrastive loss, spread-out regularization, and Matryoshka learning supporting 768/512/256/128-dim truncation), with checkpoint averaging and int4 QAT checkpoints. Reported results include MTEB(Code) Mean(Task) 78.7, MMEB-v2 total 59.0 (smallest-parameter model), MIEB(lite) 60.2, and native-audio MSEB(Retrieval) 69.54 versus 57.59 via ASR; under Q4_C quantization, peak inference memory on a Pixel 11 Pro is 191MB for text and 567MB for full multimodal.

## Practical use

Developers deploying multimodal retrieval, classification, clustering, or RAG on constrained or on-device settings can pick quantized checkpoints, truncated dimensions, visual token budgets (70–1120), and per-modality encoders to balance quality and cost. Ablations (simpler PLE helps, contrastive finetuning beats continued distillation, training the visual encoder beats freezing, native audio beats ASR) directly inform multimodal embedding training design, and per-task benchmark scores aid model selection.

## Evidence and limitations

All quality claims are self-reported benchmark results with differing parameter thresholds per benchmark (e.g., under 1B for MTEB, under 2B for MMEB-v2), excluding models with over 25% training-data contamination; ablations used intermediate recipes whose scores may not match the final model. Video performance can drop beyond a 280 token budget (though visual-document tasks benefit from more), some zero-shot paralinguistic audio tasks are weak (e.g., VoxPopuliGenderClustering 0.40), and there is no independent third-party verification.

[Source](https://arxiv.org/pdf/2610.37364)
