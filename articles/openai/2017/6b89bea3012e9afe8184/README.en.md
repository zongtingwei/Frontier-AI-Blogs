# Meta-learning for wrestling

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-11

The article extends MAML's optimization objective from single environments to pairs of environments, letting policies adapt continually through parameter updates using rewards from a few interactions in a new environment. The study compares fixed and adaptable policies in multi-round wrestling among four-, six-, and eight-legged simulated robots, reporting that adaptable policies quickly defeat stronger non-meta-learning opponents and can adapt to partial limb malfunction. The MuJoCo environments and trained policies from the experiments were also released.

## Practical use

It serves as a research reference for online adaptation in multi-agent competition and for adjusting robot policies after changes to the robot's own body.

## Evidence and limitations

The results come from simulated wrestling and simulated body failures; the article notes new environments must not deviate too much from existing ones, and adaptation on physical robots or arbitrary distribution shifts is not demonstrated.

[Source](https://openai.com/index/meta-learning-for-wrestling)
