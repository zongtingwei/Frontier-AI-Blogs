# Interpretable Machine Learning Through Teaching

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-15

The article proposes a two-stage teaching method: a student network is first trained with randomly sampled examples, then a teacher network is trained to select a small set of examples that best communicate the target concept, keeping machine-to-machine communication aligned with human-understandable concepts. The study covers Boolean, hierarchical, probabilistic, and rule-based concepts, with teachers typically varying irrelevant attributes while keeping shared ones. The authors report that human subjects judged concepts more accurately using teacher-selected examples than random ones.

## Practical use

Provides a method reference for teaching example selection and interpretable agent communication, particularly explaining why staged training helps avoid arbitrary encodings that neither side can understand.

## Evidence and limitations

The study only examined teaching via examples. The article does not give human experiment sample sizes or specific improvement magnitudes, and does not validate broader communication forms.

[Source](https://openai.com/index/interpretable-machine-learning-through-teaching)
