# Summarizing Books with Human Feedback: Recursive Task Decomposition and Alignment Research

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-09-23

OpenAI fine-tuned GPT-3 into a book summarization model that summarizes sections first, then recursively aggregates them into higher-level summaries. In human evaluations, readers who had read the book rated the summaries 6/7 (close to average human-written summaries) 5% of the time and 5/7 15% of the time; the model achieved the then-best book summarization results on the BookSum dataset, and its summaries let a zero-shot QA model achieve competitive scores on NarrativeQA. The approach combines RL from human feedback with recursive task decomposition, making evaluation faster and more traceable, and is not limited by the model's context length.

## Practical use

Shows a hierarchical generation and evaluation pipeline for long-text summarization, and how recursive decomposition eases the difficulty of supervising whole-book outputs — useful as a case study in scalable alignment research.

## Evidence and limitations

Results come from OpenAI's blog and paper at the time (arXiv:2109.10862); example books are public-domain and in GPT-3's pretraining data, with separate evaluation only on unseen books. Quality scores come from limited human evaluations (5% and 15%) and do not reflect general performance.

[Source](https://openai.com/index/summarizing-books)
