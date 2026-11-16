# Safe and Efficient Off-Policy Reinforcement Learning (Retrace(λ) Technical Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0b19fc1e30bfb2093c59bd5673559cf1a1398cd2c8245db7768706fb21cc9214.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-11-07

The report introduces Retrace(λ), a return-based off-policy RL algorithm that uses importance sampling ratios truncated to 1 in the trace coefficients, c_s = λ·min(1, π/µ). The authors unify several off-policy algorithms (importance sampling, Q^π(λ), Tree-backup(λ)) under a common operator form and prove that for any policies π and µ, as long as c_s ∈ [0, π/µ], the operator is a γ-contraction in both policy evaluation and control, making Retrace(λ) safe (guaranteed convergence for any off-policy degree) and efficient (trace is not truncated near on-policy, so full returns can be used). The online control algorithm converges almost surely to Q* without the GLIE assumption, and as a corollary the authors give the first proof of convergence for Watkins' Q(λ). In experiments on 60 Atari 2600 games with a DQN architecture and experience replay, Retrace(λ=1) scored an average of 0.8698 and was best on 30 games, outperforming TB(λ) (0.8158, best on 15 games) and Q-Learning.

## Practical use

Useful for understanding the convergence theory and design trade-offs of off-policy return-based algorithms: the report compares variance, convergence guarantees, and near-on-policy efficiency across algorithms in a unified operator framework (Table 1), the contraction proof approach can transfer to other trace-coefficient designs, and the experimental setup (multi-threaded CPU framework, replay memory of 62,500 transitions per thread, hyperparameter sweep results) serves as a reproduction reference.

## Evidence and limitations

The theoretical results rely on technical assumptions, including Markov trace coefficients, gradually greedy target policies with ε_k→0, and asymptotic commutativity of P^πk and P^πk∧µk, which the report itself lists as open problems to remove. Experiments cover 60 Atari 2600 games with 4 random seeds per configuration and are DeepMind self-reported results; the advantage of λ=1 is noted to hold at least in deterministic environments, and the theory guarantees contraction of the expected operator, which does not directly translate to performance guarantees under deep networks and function approximation.

[Source](https://arxiv.org/pdf/1606.02647)
