---
article_id: f03a455216b50f7f4fa1
source_content_hash: 0aaf269ef184a6410ca0777367b28e90b64f1b8777cba2fab457b0dd3bf86296
source_summary_hash: 4c214f3fa5182918bdbc5e977d36aa67e6c257f9a933393a51ca60e5173c43c9
generated_at: '2026-11-13T10:51:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SoLU with LayerNorm appears to achieve competitive ML and training
  performance compared to a standard transformer.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 275ea33402d7d206603cb110fbc17da4c8232e022a45d0ebf7f691caef823f37
---

# Softmax Linear Units

The research proposes the SoLU activation function, followed by LayerNorm, keeping loss and downstream performance roughly at baseline in the Transformers tested. In randomized blind review, the share of MLP neurons quickly given plausible explanations rose from about 35% to 60% in models with one to forty layers, but the gain weakened markedly in a sixty-four-layer model. The study also found LayerNorm may restore suppressed distributed features, meaning more interpretable neurons does not imply superposition has been eliminated.

## Practical use

A proof of concept for architecture design aimed at mechanistic interpretability, plus leads for studying how MLPs handle token identification in early layers, abstract concepts in middle layers, and output transformations in late layers.

## Evidence and limitations

Human quick judgments are not rigorous verification, and systematic negative-example checks are missing; results are limited to specific architectures and data, gains on larger models are uncertain, and hidden features may still hinder full mechanistic understanding.

[Source](https://transformer-circuits.pub/2022/solu/index.html)
