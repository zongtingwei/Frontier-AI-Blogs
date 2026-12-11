# Emergent tool use from multi-agent interaction

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-17

This post describes OpenAI's hide-and-seek research, where hiders and seekers trained via multi-agent self-play receive only team-based rewards with no explicit incentive to use objects, yet six strategies and counter-strategies emerge sequentially, including tool use with boxes and ramps. Training reused infrastructure from OpenAI Five and Dactyl, with entity-centric attention representations, self-play, and Proximal Policy Optimization; large batch sizes were critical to progression. The post reports that 8k and 16k batch sizes failed to reach stage 4 (ramp defense) within a given number of episodes while 32k and above did, and that larger batches mainly shortened wall-clock convergence time with little effect on sample efficiency.

## Practical use

Useful for understanding how multi-agent competition can spontaneously produce tool use via autocurriculum; the comparison with count-based intrinsic motivation, and the discussion of multi-agent evaluation metric limitations and the transfer task suite, are valuable for designing unsupervised skill learning and multi-agent environment evaluations.

## Evidence and limitations

Results come from OpenAI's simulated physics environment at the time and are a research report; transfer tests showed hiding skills were hard to generalize to other tasks with few samples, and the post itself acknowledges limited transfer. Conclusions are the authors' views and do not imply the method applies directly to real-world scenarios.

[Source](https://openai.com/index/emergent-tool-use)
