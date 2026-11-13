# Weak-to-strong generalization

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-14

The article uses small models supervising large models as an experimental analogy for human oversight of superhuman AI, studying whether a strong model can extract task intent from incomplete or incorrect labels. By encouraging the strong model to stay confident and disagree with the weak supervisor when needed, GPT-2-level supervision of GPT-4 on NLP tasks yielded results typically between GPT-3 and GPT-3.5; the study also explores early stopping and stepwise supervision methods.

## Practical use

Provides an actionable experimental framework for studying capability recovery from weak labels and supervision generalization; the released code offers an entry point for comparing methods.

## Evidence and limitations

Results are proof-of-concept on specific tasks; the method remains ineffective on ChatGPT preference data. Key differences exist between small-model-supervising-large-model and humans supervising superhuman systems, so future alignment problems cannot be considered solved.

[Source](https://openai.com/index/weak-to-strong-generalization)
