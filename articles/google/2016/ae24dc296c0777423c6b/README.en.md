# Learning values across many orders of magnitude

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/859cf1049948563f6de5dd9f470e1b05a7426d12a1781f596c2a9edc7fee5f08.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-08-16

This NIPS 2016 technical report introduces Pop-Art (Preserving Outputs Precisely, while Adaptively Rescaling Targets), which adaptively normalizes regression targets during learning updates, addressing that most learning algorithms are not scale-invariant to the approximated function. Motivated by DQN's clipping of Atari rewards to [-1,1], which alters the optimization objective and changes qualitative policy behavior (e.g., in Ms. Pac-Man, distinguishing rewards for eating ghosts vs. pellets), the method combines ART—estimating target mean and variance via an exponential moving average to update scaling Σ and shift µ—with POP—transforming the final layer's weights W and bias b when normalization parameters change so unnormalized outputs are preserved exactly for all inputs. Proposition 2 bounds normalized targets at ±√((1−β)/β) (e.g., (−100,100) for β=10⁻⁴), and Proposition 3 proves a duality between Pop-Art SGD and a normalized SGD. Experiments: on a binary regression task with sparse large targets (65535 once per 1000 samples), Pop-Art clearly outperformed unnormalized SGD and Art (normalization without output preservation); on Atari with Double DQN, Pop-Art shrank the median gradient-norm range across 95% of games to under about two orders of magnitude (versus over six without normalization or clipping); after 200M frames, the unclipped Pop-Art version was no worse than the clipped version on 32 of 57 games, with a median difference of +0.4% and mean difference of +34%, large gains on Centipede and Gopher, but drops on Video Pinball and Star Gunner.

## Practical use

Shows how to normalize targets when their scale is unknown or changes as the policy improves in online/reinforcement learning. The report provides complete pseudocode (including minibatch, percentile normalization extensions, and initialization corrections), proofs of bounds on normalized targets, and empirical analysis of how reward clipping changes policy behavior—useful for stable value function approximation and avoiding hand-tuned clipping heuristics.

## Evidence and limitations

Atari results reflect the experimental setup of that time (200M training frames, 30 minutes/108,000 frames per game, 100-episode evaluation), and Double DQN+Pop-Art was only slightly better overall than the clipped version, with some games clearly worse; both agents used γ=0.99 in evaluated games, which is myopic and may affect fair comparison of long-term scoring strategies. The proof of percentile equivalence holds only for normal or uniform distributions, and the method reflects only results reported at the time, not a conclusion later broadly validated.

[Source](https://arxiv.org/pdf/1602.07714)
