# Unifying Count-Based Exploration and Intrinsic Motivation

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/60986ae96951ffb96016f136eeb79a8feda9db0338edbbe163c95551b25e78bd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This Google DeepMind NIPS 2016 paper addresses exploration in non-tabular reinforcement learning by deriving pseudo-counts from an arbitrary density model: from the model's encoding and recoding probabilities for a state, it solves for a pseudo-count that generalizes visit-count-based exploration to large state spaces. The paper relates pseudo-counts to information gain and prediction gain (Theorem 1: prediction gain lies between information gain and an upper bound on the inverse pseudo-count) and gives an asymptotic analysis of the ratio of pseudo-counts to true counts (Theorem 2). Experiments use a simplified pixel-level CTS density model on Atari 2600 raw pixels, converted into an exploration bonus with β=0.05 and combined with a modified Double DQN: on Montezuma's Revenge, after 50 million frames the agent stably passes 15 of 24 rooms on the first level, with a single run reaching 6,600 points at 100 million frames, surpassing previously published results; significant gains also appear on Freeway, Venture, and other hard-to-explore games. Adding the bonus to A3C (A3C+) across all 60 games reduces the number of games below random-level performance from 15 to 10, with median performance above baseline.

## Practical use

Provides a directly implementable method for applying count-based exploration in sparse-reward, hard-to-explore environments: estimating pseudo-counts from raw pixels with a density model (e.g., CTS) and converting them into an exploration bonus. The paper also gives theoretical links between pseudo-counts and information gain plus asymptotic consistency conditions, useful for designing new exploration bonuses and understanding their guarantees.

## Evidence and limitations

Experiments cover only Atari 2600 games via ALE, and the paper focuses on countable state spaces; pseudo-count definitions for continuous states are unvalidated. Pseudo-counts approximate true counts with biased ratios, theoretical guarantees mostly hold in the tabular case (authors only claim non-tabular results seem provable), and the mismatch between DQN and density model learning rates is unresolved.

[Source](https://proceedings.neurips.cc/paper_files/paper/2016/file/afda332245e2af431fb7b672a68b659d-Paper.pdf)
