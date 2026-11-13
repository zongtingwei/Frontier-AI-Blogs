# Reducing Policy-Gradient Variance with Action-Dependent Factorized Baselines

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/0527e5f70100dd555c6ce08d94f19d20184ae5ea7053bf5c32a6aabfbba86df4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-20

To address high policy-gradient variance, the report exploits policy factorization to construct a baseline for each action component that depends on the state and other action components but not that component's sampled value, proves that subtraction remains unbiased under conditional independence, and derives optimal baselines and variance differences relative to state-only baselines under an additional gradient-component orthogonality assumption. The implementation fits a single action-value function and generates baselines through Monte Carlo marginalization or by replacing the sampled coordinate with its mean action; continuous-control experiments use random Fourier feature baselines with matched trainable parameter counts and natural policy gradients, reporting better learning on Hopper, HalfCheetah, Ant, and a 30-dimensional dexterous-hand door-opening task, with similar performance from the two marginalization approximations. Across five random seeds in synthetic target-matching experiments, mean iterations to a specified threshold fall from 671.5 to 595.5 in the 2,000-dimensional task, an 11.3% reduction, but do not improve in the 12-dimensional task; blind peg-in-hole and two-agent communication experiments also show faster learning when baselines receive extra training-time information, although all results are simulated or synthetic and practical configurations using GAE still involve a bias–variance tradeoff.

## Practical use

The work offers a reusable variance-reduction approach for high-dimensional continuous control and multi-agent training, including how to give only the training baseline extra state information while preserving the deployed policy's observation constraints. Comparisons with controlled parameter counts also provide a useful evaluation design.

## Evidence and limitations

The optimality analysis requires the additional gradient-orthogonality assumption, whereas the unbiased baseline construction itself does not; generally correlated actions require baselines tailored to their dependency structure. The roughly 10% improvement concerns iterations to a threshold in a specific synthetic task, not runtime or universal benefits, and practical performance is also affected by value-function approximation errors and bias introduced by GAE.

[Source](https://arxiv.org/pdf/1803.07246)
