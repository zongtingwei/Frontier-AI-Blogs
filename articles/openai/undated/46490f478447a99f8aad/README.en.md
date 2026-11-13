# Using Demonstrations to Ease Sparse-Reward Exploration in Reinforcement Learning

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/d28ea1cd0d2644378a576d825d9e1ca9af1d23714bc5cde1f5b5ff8ff2fe09a1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report extends DDPG and Hindsight Experience Replay (HER) with a separate demonstration replay buffer, an auxiliary behavioral-cloning loss, and a Q-filter that applies imitation only when the value network rates the demonstrated action above the current policy's action, optionally resetting training episodes to intermediate demonstration states to expose the policy to high-reward states; experiments use a simulated Fetch arm in MuJoCo, object-position observations, and 100 human demonstrations for continuous-control and multistep stacking tasks. Relative to HER, pushing and sliding required approximately one-quarter and one-half as many steps to converge, respectively, and the method solved pick-and-place where HER failed under the tested conditions; with fully sparse rewards, three-block stacking reached 99% success without resets and four-block stacking reached 54% with resets, while six-block stacking reached 32% with per-block rewards and resets. Ablations found behavioral-cloning loss especially important for long tasks, while Q-filter improved shorter tasks inconsistently on longer ones and resets could hurt simpler tasks; stacking figures are medians of each seed's best success rate, the six-block task used only one seed, and all results are simulated rather than evidence of reliable physical-robot performance.

## Practical use

The method provides a comparable approach to incorporating demonstrations into sparse-reward continuous control. Its ablations clarify the roles of ongoing imitation constraints, value-based filtering, and resets to demonstration states, helping guide robotic simulation experiments and baseline selection.

## Evidence and limitations

Difficult tasks require extensive interaction, demonstrations were manually screened—with more than half rejected during collection for six-block stacking—and arbitrary-state resets depend on environment support. Four- and five-block tasks each used only two random seeds and the six-block task only one, while reporting best-performance statistics does not establish training stability or real-world deployment success rates.

[Source](https://arxiv.org/pdf/1709.10089)
