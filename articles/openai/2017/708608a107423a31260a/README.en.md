# Improving Exploration in Deep Reinforcement Learning with Hash-Based Counts

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/354c402be3e65d8b5ed999db97138973e7a65a42ef1e9663a29951ce86959448.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-12-05

The report extends classic visit-count exploration to continuous and high-dimensional state spaces by hashing similar states to the same code and adding a reward inversely proportional to the square root of the visit count, using environment plus exploration rewards during training but only environment rewards for evaluation; representations include random-projection SimHash, hand-designed BASS image features, and an autoencoder with noise and binarization constraints whose learned codes are further reduced for counting. All main experiments use TRPO: SimHash achieved nonzero returns on all four sparse-reward continuous-control tasks while the Gaussian action-noise baseline failed on all four, and compared with VIME it performed similarly on MountainCar, better on SwimmerGather, and worse on HalfCheetah; after 50 million time steps on six Atari games, the autoencoder approach scored 5214 on Frostbite versus 2869 for the baseline, but BASS scored only 238 on Montezuma’s Revenge versus 3439 for the comparison pseudo-count method. Supplementary experiments show that hash granularity, reward coefficients, and task-relevant features affect results, with overly fine codes treating irrelevant changes as novel states and excessive exploration rewards overwhelming task rewards, so the report establishes a useful baseline on selected benchmarks of its time rather than general optimality in high-dimensional settings.

## Practical use

The method offers a sparse-reward reinforcement-learning exploration baseline for comparing how raw observations, hand-designed features, and learned representations affect state counting. Its granularity and reward-coefficient experiments also help analyze exploration diverted by irrelevant novelty.

## Evidence and limitations

Main experiments cover only four continuous-control tasks and six Atari games, with most image experiments using five random seeds and the autoencoder approach using three. Cross-algorithm comparisons are also affected by differences in policy optimization and experience reuse, while continued autoencoder updates may change the codes, preventing direct application of theoretical guarantees for classic tabular count methods.

[Source](https://arxiv.org/pdf/1611.04717)
