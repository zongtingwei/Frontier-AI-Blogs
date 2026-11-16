# Creating Interactive Agents with Imitation Learning (MIA)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-08

This blog introduces DeepMind's Multimodal Interactive Agent (MIA), which combines visual perception, language comprehension and production, navigation, and manipulation in the 3D Playhouse environment to interact physically and linguistically with humans. Training combines behavioural cloning with self-supervised learning, using 2.94 years of real-time human interaction data collected via language games; MIA achieved over 70% success rate in human-rated online interactions, about 75% of the human success rate as solvers. Fewer than 12 hours of interaction sufficed to learn a new object and 1 hour of demonstrations for the new verb 'to clear', and performance increased appreciably with dataset and model size.

## Practical use

Documents data collection, hierarchical-control training strategies, and few-shot adaptation results for multimodal interactive agents—useful as a reference for training and evaluating such agents.

## Evidence and limitations

Results are based on the simulated Playhouse environment and human evaluations at the time; the blog notes that open-ended behaviour poses major evaluation challenges, and feedback-based learning is deferred to future work.

[Source](https://deepmind.google/blog/creating-interactive-agents-with-imitation-learning)
