# Building High-level Features Using Large Scale Unsupervised Learning (Google 2012 ICML technical report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ea38de471ff8fb9bdf5a36a57cecea924b353a0f2394cbcd419bfa72f052aabb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report asks whether class-specific high-level feature detectors can be learned from unlabeled images alone. It uses a nine-layer locally connected sparse autoencoder with local receptive fields, L2 pooling, and local contrast normalization (no weight sharing, not convolutional), with 1 billion parameters, trained on 10 million 200x200 images sampled from YouTube videos. Training ran for three days on a 1000-machine cluster (16,000 cores) using the DistBelief framework for model parallelism and asynchronous SGD. The network's best neuron achieved 81.7% accuracy on face detection (test set of 13,026 LFW faces plus ImageNet distractors, versus 64.8% for always predicting the negative class), with invariance to translation, scaling, and out-of-plane rotation; it also learned cat face (74.8%) and human body (76.7%) detectors, all outperforming linear filters and baselines such as deep autoencoders and K-means. After unsupervised pretraining with these features, it achieved 15.8% accuracy on ImageNet's 22,000 classes, a 70% relative improvement over the previous best (19.2% on the 10K-class version, 15% relative). Ablations show removing contrast normalization drops face accuracy to 78.5%, and removing face-containing images from training drops it to 72.5%.

## Practical use

A useful technical reference for an early representative large-scale unsupervised/self-supervised pretraining work: DistBelief's model parallelism and asynchronous SGD implementation, the locally connected non-shared-weight architecture, neuron selectivity testing protocols and numerical optimization visualization, and quantified gains of unsupervised pretraining on large-scale ImageNet classification.

## Evidence and limitations

Conclusions rest on the report's own test sets and a specific training setup; the cluster scale (1000 machines for three days) was an exceptional resource at the time. Accuracies are single-neuron best-threshold classification results, the ImageNet data splits differ somewhat from prior work with validation performance varying slightly by split, and the report is research-only with no product deployment results.

[Source](https://static.googleusercontent.com/media/research.google.com/en//archive/unsupervised_icml2012.pdf)
