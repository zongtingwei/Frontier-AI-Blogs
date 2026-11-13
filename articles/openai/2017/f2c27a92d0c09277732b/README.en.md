# Third-person imitation learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-06

This research proposes unsupervised third-person imitation learning, in which an agent learns from demonstrations of a teacher completing tasks from a different viewpoint, without any provided correspondence between teacher and student states. The method uses domain confusion to learn domain-agnostic features, reducing the amount of first-person demonstration data required. The authors report success in three simple environments: a point mass, a reaching task with a robot arm, and an inverted pendulum.

## Practical use

Serves as a research reference for training agents from observed demonstrations of others, focusing on handling viewpoint differences and the absence of cross-domain state pairing.

## Evidence and limitations

The 'unsupervised' setting still takes teacher demonstrations as input. Validation is limited to simple goals and simple environments; the summary gives no performance numbers and does not demonstrate applicability to complex real-world video.

[Source](https://openai.com/index/third-person-imitation-learning)
