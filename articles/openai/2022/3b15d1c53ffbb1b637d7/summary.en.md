---
article_id: 3b15d1c53ffbb1b637d7
source_content_hash: bb57a93e439bf1e0896b9166b4ad9f2bd011b62f98bc94393b06a978b620e324
source_summary_hash: 8fbd0cc3f9cd965d829292ccf8b55ea7e35808d8e61bec7675edbef810ae5e36
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: neighboring pieces of text on the Internet as positive pairs.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: e1b65de7b2fae091d72433d86ff604b63c47c20224d3def06711fcf058ea7b1e
---

# Learning Text and Code Embeddings Through Contrastive Pre-Training

The report studies a unified embedding approach initialized from GPT for text and Codex for code, using adjacent internet passages and docstring–implementation pairs as positive examples, large-batch contrastive training with in-batch negatives and bidirectional cross-entropy, end-of-sequence hidden states as vectors, cosine similarity for matching, and offline indexes for retrieval. Text models scale from 300 million to 175 billion parameters: the largest unsupervised model averages 91.8% accuracy across seven linear-probe classification tasks, improving on previous best unsupervised and supervised embeddings by 4% and 1.8%, respectively; corresponding retrieval metrics improve over the previous best unsupervised methods by 23.4% on MSMARCO, 14.7% on Natural Questions, and 10.6% on TriviaQA, while supervised MSMARCO fine-tuning yields an average score of 52.8 across eleven BEIR transfer retrieval tasks. The code model improves on the previous best CodeSearchNet result by 20.8% across six languages with 1,000 candidates per query, but scaling from 300 million to 1.2 billion parameters offers no clear benefit; text models trail existing methods on sentence similarity, and longer training improves retrieval and classification while degrading sentence similarity, showing that these capabilities are not interchangeable.

## Practical use

The report informs embedding systems for text classification, semantic retrieval, and code search, providing experimental evidence for pretrained initialization, large batches of negatives, supervised transfer, and offline indexing with single-vector representations. It also suggests evaluating retrieval and sentence similarity separately when selecting checkpoints.

## Evidence and limitations

Results apply to the tested benchmarks and comparisons rather than establishing superiority on every task; BM25 still achieves the best average performance in the unsupervised BEIR setting. Model selection favors retrieval and classification, large-batch training requires substantial computation, and the report discusses propagation of training-data biases without sufficient bias evaluation or validated mitigation.

[Source](https://arxiv.org/pdf/2201.10005)
