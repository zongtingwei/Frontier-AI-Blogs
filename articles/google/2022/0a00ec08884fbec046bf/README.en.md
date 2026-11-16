# Learning Robust Real-Time Cultural Transmission Without Human Data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-03-03

Agents were trained in procedurally generated 3D navigation worlds to visit goals in a randomized order, with demonstrations supplied by an expert bot. MEDAL-ADR combines memory, expert dropout, attentional bias toward the expert, and automatic domain randomization. It enabled agents to infer and recall demonstrations in real time and outperformed ablations on held-out and out-of-distribution tasks. Although no human data was used in training, agents could learn new behaviors from a single human demonstration, retain them after the expert departed, and develop interpretable neurons encoding social information and goal states.

## Practical use

The work identifies a minimal set of training ingredients that jointly support real-time imitation, long-term recall, and cross-task generalization, offering a basis for studying cultural evolution in agents without human training data.

## Evidence and limitations

The evidence comes from simulated navigation environments used as representatives of some human skills. It does not directly generalize to real societies, the full range of human skills, or general intelligence; single human demonstrations demonstrate test-time generalization only.

[Source](https://deepmind.google/blog/learning-robust-real-time-cultural-transmission-without-human-data)
