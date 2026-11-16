# Filtering Variational Objectives (FIVO): A Tighter Log-Likelihood Lower Bound Built from Particle Filter Estimators

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7295302c6a2209a047ab0164aaa11d8fb71cb21c5dd948d460da4d439d0f889c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-11-12

The report proposes the Filtering Variational Objective (FIVO), which takes the logarithm of the particle filter's unbiased estimate of the marginal likelihood as a surrogate objective for maximum likelihood training of latent variable models, generalizing the ELBO. It proves lower-bound and convergence properties for general Monte Carlo objectives (MCOs), showing that an MCO's tightness is related to the estimator's relative variance; since the particle filter estimator's variance grows more favorably than naive importance sampling for sequence models (in some cases linearly rather than exponentially with time steps), FIVO can yield tighter bounds than IWAE. Experiments train VRNNs on four polyphonic music datasets and TIMIT speech, where FIVO significantly outperforms ELBO and IWAE on all datasets (on some music tasks by more than 1 nat/time step); the report also finds that omitting the resampling gradient term works well in practice (despite being biased), and that FIVO-trained models show no KL collapse and do not discard their stochastic states.

## Practical use

Provides a training objective that is tighter than ELBO/IWAE for neural latent variable models with sequential structure, along with a theoretical analysis framework. The connection between MCO tightness and estimator variance, the empirical finding that resampling gradients can be omitted, and the methodological discussion of comparing models across different bounds can guide variational training practice for sequence generation models.

## Evidence and limitations

FIVO is not provably tighter than ELBO/IWAE in all cases; its sharpness guarantees apply only to models with a specific independence structure (where the optimal q does not condition on future observations). Omitting the resampling gradient is a biased gradient that could theoretically cause divergence, so that finding is purely empirical. Experiments cover only VRNN on music and speech benchmarks; FIVO-trained q performs worse when evaluated with ELBO/IWAE, absolute log-likelihood cannot be computed directly, and comparisons rely on lower bounds.

[Source](https://arxiv.org/pdf/1705.09279)
