# Matching Networks for One Shot Learning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b7de55ec0d5ba731f1646e6734167551b98253c2de7a7e8f26944de5c3095844.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-12-29

A Google DeepMind technical report (arXiv:1606.04080) proposes Matching Networks, framing one-shot learning as a set-to-set mapping: given a small labeled support set and an unlabeled sample, a softmax attention over cosine distances outputs the label prediction, formally unifying KDE and kNN approaches. The embedding functions f and g can be conditioned on the whole support set via Full Context Embeddings (a bidirectional LSTM and an attLSTM with read-attention). Training uses episodic meta-learning under the principle that training and test conditions must match, sampling class sets, support sets and batches (e.g., 5-way 1-shot) from a task distribution. Evaluation spans Omniglot, ImageNet (rand, dogs, and the newly proposed miniImageNet), and Penn Treebank: Omniglot 20-way 1-shot improves from 88.0% to 93.8%, miniImageNet 5-way 1-shot reaches 46.6% (with FCE and fine-tuning), and randImageNet 5-way 1-shot improves from an Inception baseline of 87.6% to 93.2%; however, dogsImageNet gives 58.8% versus the baseline's 59.8%, and on the language task accuracy is roughly half the LSTM-LM oracle ceiling (38.2% at k=3 vs 72.8%).

## Practical use

Useful for understanding model design and training strategies of early few-shot/meta-learning methods, including the attention matching formula, FCE architecture details, and the definitions and class splits of benchmarks like miniImageNet; suitable for reproduction comparisons or teaching the combination of non-parametric memory and metric learning.

## Evidence and limitations

The report notes that per-gradient-update compute cost grows as the support set enlarges, and performance drops about 1% on fine-grained labels (dogsImageNet), which the authors attribute to the sampling strategy not being tailored to fine-grained label sets. Language-task results lag far behind a fully trained LSTM-LM (the model uses only a simple encoder), FCE gave no clear improvement on Omniglot, and all numbers are experimental values as of the report's publication.

[Source](https://arxiv.org/pdf/1606.04080)
