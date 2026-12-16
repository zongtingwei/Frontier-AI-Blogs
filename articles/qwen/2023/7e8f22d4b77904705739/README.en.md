# Chinese CLIP: Contrastive Vision-Language Pretraining in Chinese

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/ab842b489d164dd72e270e6efce2e32c0244126d53beefc189d808f222a96264.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-05-23

The report introduces Chinese CLIP (CN-CLIP), a family of 5 models (77M to 958M parameters: CN-CLIPRN50, ViT-B/16, ViT-L/14, ViT-L/14@336px, ViT-H/14), with image encoders initialized from OpenAI CLIP or LAION CLIP weights and text encoders from Chinese RoBERTa. Pretraining uses a two-stage method—Stage 1 freezes the image encoder for LiT (locked-image tuning), Stage 2 unfreezes and contrastively fine-tunes all parameters—on roughly 200M image-text pairs drawn mainly from the LAION-5B Chinese subset (~108M) and the public Wukong portion (~72M), plus translated data and ~20M internal data. On three Chinese cross-modal retrieval benchmarks (MUGE, Flickr30K-CN, COCO-CN), CN-CLIP outperforms baselines like Wukong and R2D2 in zero-shot and fine-tuned settings—for example, CN-CLIPViT-B/16 reaches 71.1 zero-shot MR on MUGE, 17.0 MR above Wukong ViT-B/32, and CN-CLIPViT-H/14 reaches 78.8 zero-shot MR on MUGE. It is competitive with CLIP and ALIGN on 10 ELEVATER ICinW zero-shot image classification datasets (average 62.3). The report also provides TensorRT/ONNX deployment models with visual representation inference speeds 1.3x to 9.5x PyTorch and MUGE zero-shot MR degradation no more than 0.1; ablations show the two-stage method beats pretraining from scratch, but the models struggle with negation and fine-grained noun classification.

## Practical use

Useful for understanding the two-stage design and data construction for Chinese cross-modal contrastive pretraining, and as a reference for building language-specialized CLIP-like models combining initialization, LiT, and contrastive fine-tuning. The TensorRT/ONNX conversion pipeline with speedup and accuracy-retention figures supports engineering deployment decisions, and ablations help judge whether to use LiT on native-language versus translated data.

## Evidence and limitations

Evaluation uses the MUGE validation set and Flickr30K-CN/COCO-CN test sets; COCO-CN zero-shot results may suffer data leakage since pretraining data includes its machine-translated version (flagged by the report). Pretraining data (~200M) is smaller than some contemporaneous work and contains noisy image-text mismatches; CN-CLIPRN50 is clearly weaker than ViT variants and small-model distillation remains unsolved; zero-shot classification depends on Chinese label translation and prompts (e.g., FGVC-Aircraft); the model handles negation poorly (on KITTI-Distance, changing 'others' to 'no cars' drops accuracy from 49.9 to 25.9). All results are author-reported, not independently reproduced.

[Source](https://arxiv.org/pdf/2211.01335)
