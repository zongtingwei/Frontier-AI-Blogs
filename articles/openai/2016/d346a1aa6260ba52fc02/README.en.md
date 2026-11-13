# Universe: A Platform for Training Agents Across Games and Applications

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-12-05

The article introduces Universe, released at the time, which standardizes screen pixels and keyboard/mouse actions as an agent interface via VNC, and connects games, web pages, and other applications through containers and reward channels. The initial release includes 1,000 Flash games, of which 100 have reward functions, plus browser tasks and other environments. The authors report that some games and web tasks can be solved with reinforcement learning or human demonstrations, while cross-task experience transfer and general problem solving remain goals not yet achieved.

## Practical use

A useful reference for building experimental platforms for GUI-based agents, covering concrete details such as remote environment encapsulation, human demonstration collection, score recognition, and latency handling.

## Evidence and limitations

A unified interface does not mean agents can already complete all application tasks; some games only had licensing for integration, and transfer benchmarks and data releases were still planned. The reported results also do not demonstrate that general intelligence has been achieved.

[Source](https://openai.com/index/universe)
