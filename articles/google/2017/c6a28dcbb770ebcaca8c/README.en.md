# DeepMind and Blizzard open StarCraft II as an AI research environment

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-09

SC2LE supplied Blizzard's machine learning API and first Linux tools, anonymized replays, DeepMind's open-source PySC2, reinforcement-learning mini-games, and a joint paper, providing interfaces and benchmarks for StarCraft II research. The environment features delayed rewards, partially observed maps, multiple sub-goals, and a large hierarchical action space; agents performed well on mini-games, but strong full-game baselines including A3C could not win even against the easiest built-in AI. Blizzard then planned to grow replays from 65,000 to over half a million to support imitation learning, sequence prediction, and long-term memory research.

## Practical use

Researchers could use the API, feature layers, mini-games, and replays to construct tasks, reproduce baselines, and separately evaluate exploration, planning, imitation learning, and related abilities.

## Evidence and limitations

Full-game failures describe only the tested early baselines, not an upper bound on AI capability. Replay expansion was a commitment at the time, and the article did not demonstrate that subsequent deep reinforcement-learning breakthroughs had occurred.

[Source](https://deepmind.google/blog/deepmind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment)
