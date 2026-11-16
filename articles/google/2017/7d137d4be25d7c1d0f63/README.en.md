# Neural Message Passing for Quantum Chemistry

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/37dc4ad74bf3da3ee000474cc85cabfad9bc9daa47f1aced6e8b8eea71467741.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-06-12

This report presents Message Passing Neural Networks (MPNN), a unified framework that recasts eight graph models—including Duvenaud's molecular convolutions, GG-NN, Interaction Networks, Molecular Graph Convolutions, DTNN, and Laplacian-based graph convolutions—into combinations of message functions, vertex update functions, and readout functions. On the QM9 dataset (~134k small molecules with H, C, O, N, F and up to 9 heavy atoms, with 13 DFT-computed properties) under a fixed split (10k validation, 10k test), the authors ran hyperparameter searches (50 per model-target) and ablations over message functions (edge networks, pair messages), virtual edges/master nodes/set2set readouts, multi-tower architectures, and input representations. The best variant, enn-s2s, using edge-network messages, set2set output, and explicit hydrogen nodes, achieved state-of-the-art results on all 13 targets with a mean error ratio of 0.68 (multiples of chemical accuracy), reaching chemical accuracy on 11 targets; a five-model ensemble reduced this to 0.52. Without spatial information, adding virtual edges, a master node, or set2set readout lowered the mean error ratio from 3.47 to 2.57–2.90, with 5 targets at chemical accuracy using topology alone; the multi-tower (towers) structure expanded hidden state dimensions at similar compute and beat the baseline on 12/13 targets.

## Practical use

Provides a unified MPNN conceptual framework and systematic ablations for molecular property prediction with graph neural networks: readers can understand equivalences between graph models and draw on concrete design findings (message function choice, explicit hydrogen nodes, distance binning, set2set readout) plus standardized QM9 comparisons when reproducing or designing chemistry prediction models.

## Evidence and limitations

Results are limited to QM9 small molecules with up to 9 heavy atoms and 13 DFT-approximated targets; chemical accuracy is measured against DFT labels rather than experimental ground truth, and DFT itself has systematic and random errors relative to real physical quantities. Though inference is ~300,000x faster than DFT, models trained with DFT-derived features (e.g., partial charges) are not usable in practice—the state-of-the-art results did not use such features—and the authors note that generalization to larger graphs/molecules remains unsolved, with no further gains from combining multi-tower with edge networks.

[Source](https://arxiv.org/pdf/1704.01212)
