# Learning Dexterity: Training a Shadow Dexterous Hand to Rotate Objects via Domain Randomization

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-30

OpenAI's blog describes Dactyl, a system using the 24-DOF Shadow Dexterous Hand trained in MuJoCo simulation with domain randomization and large-scale PPO (Rapid, 6144 CPU cores plus 8 GPUs, collecting about 100 years of simulated experience in 50 hours) to rotate a block or prism to a target orientation, transferring directly to a real robot without fine-tuning. The control network uses an LSTM to memorize environment dynamics, while a vision network estimates object pose from three RGB cameras with a CNN. The randomized policy trained purely in simulation achieved up to 50 successes (median 13) on real pose-tracking tasks, up to 46 (median 11.5) with vision-estimated poses, versus a maximum of 6 for the non-randomized policy.

## Practical use

Serves as a practical reference case for sim-to-real transfer and domain randomization, showing physical accuracy in simulation is not required for real-world manipulation. The 'surprising findings' section (tactile sensors unnecessary, randomization on a block generalized to an octagonal prism but not a sphere, systems engineering as important as algorithms, no gains from shorter reaction latency or real data) offers direct lessons for designing robot learning experiments.

## Evidence and limitations

The blog is OpenAI's official report at the time, tested on only a few objects (block, octagonal prism, sphere), with success counts based on their specific experimental setup. Generalization to unseen object categories was not systematically verified—the sphere task, whose rolling behavior randomization did not cover, performed poorly—and the system and results reflect the state of the art at that time.

[Source](https://openai.com/index/learning-dexterity)
