# Studying Language Model Training-Data Attribution and Generalization with Influence Functions

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/74cc21aa67ba7f4309982321f1ef76b26e60c3b9359832696bef918df4cff66e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-08-07

The report scales influence functions to pretrained language models with up to 52B parameters, using Eigenvalue-corrected Kronecker-Factored Approximate Curvature (EK-FAC) to compute inverse-Hessian–vector products and comparing TF-IDF candidate filtering with query batching, which compresses query gradients to low rank to share training-example gradient computation across queries and also supports influence decomposition by layer and token. Validation against the proximal Bregman response function (PBRF) on small regression and image tasks and an 810M-parameter language model finds EK-FAC approximately as accurate as LiSSA and more accurate than direct gradient inner products, with multi-query speedups of several orders of magnitude; analyses of 810M, 6.4B, 22B, and 52B models find more abstract semantic and cross-language relationships among influential examples in larger models, greater emphasis on abstract patterns in middle layers, and the top 1% of sequences accounting for 12%–52% of total positive influence across tested queries in the 22B model. Reversing order in synthetic relation and translation examples sharply reduces influence, while role-playing cases support an interpretation based on abstract imitation of training content, but these findings are local attributions around final weights and cannot directly explain the full training process or rule out complex planning mechanisms.

## Practical use

The method offers a reference for tracing outputs to training examples, comparing generalization across model sizes, and locating relevant layers and text spans. Low-rank query batching and PBRF validation can inform large-model attribution experiments, while example rewriting and order reversal can test specific generalization hypotheses.

## Evidence and limitations

The analysis covers only MLP parameters in research pretrained models, excluding attention and other parameters, preference fine-tuning, and commercial Claude models; it searches only part of the pretraining corpus, and TF-IDF filtering favors token overlap. Language-model accuracy validation uses only an 810M model, without equivalent PBRF validation at larger scales; local linear approximations cannot capture nonlinear training phenomena such as complex circuit formation, and failure to find direct copying does not rule out hidden memorization.

[Source](https://arxiv.org/pdf/2308.03296)
