# Adversarial and Virtual Adversarial Training for Semi-Supervised Text Classification

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8300274a01123e048301065024a84639cd67d6945ac2a20d662222e1cf1b22a7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-11-16

The report applies adversarial and virtual adversarial training to text classification by adding bounded perturbations to continuous word embeddings normalized using word frequencies in unidirectional or bidirectional LSTMs pretrained as language models, avoiding direct perturbation of discrete word inputs; adversarial training uses ground-truth labels to construct perturbations that increase classification loss, while virtual adversarial training uses labeled and unlabeled examples to constrain the KL divergence between predictions before and after perturbation, estimating the perturbation direction with a second-order approximation and one power iteration. Experiments on five datasets show that virtual adversarial training reduces IMDB test error from 7.39% to 5.91%, combining both losses achieves 5.40% error on Elec and 6.68% on RCV1 with a bidirectional LSTM, and virtual adversarial training reduces error from 0.90% to 0.76% on fully supervised DBpedia; random-perturbation controls on IMDB, learning curves, and nearest-neighbor analyses of word vectors also support its regularization effect. On Rotten Tomatoes, however, virtual adversarial training alone increases error from 17.9% to 19.1%, while combined training reduces it to 16.6%; the authors suggest that the unlabeled loss overwhelms the supervised signal and explicitly state that the method aims to stabilize the classification function rather than defend against actual malicious text inputs.

## Practical use

The method offers a reference for using unlabeled corpora to improve sentiment and topic classification, while random-perturbation controls, loss combinations, and comparisons between unidirectional and bidirectional LSTMs inform regularization ablations. The Rotten Tomatoes counterexample helps examine the balance between consistency constraints and supervised signals.

## Evidence and limitations

Evidence is limited to the five reported text-classification datasets and pretrained LSTM settings, and results that were leading at the time do not establish current standing. Rotten Tomatoes uses five random splits, the proposed explanation for its performance decline is the authors’ conjecture, embedding quality is supported mainly by nearest-neighbor examples, and applications to machine translation, question answering, video, and speech are proposed directions rather than validated results.

[Source](https://arxiv.org/pdf/1605.07725)
