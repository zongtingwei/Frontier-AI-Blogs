# Summarizing books with human feedback

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-09-23

The research decomposes whole-book summarization recursively into short section summaries and higher-level summaries, fine-tuning GPT-3 with human feedback so evaluators can review long outputs via local summaries. OpenAI reported that the best model received 6/7 scores from evaluators who had read the original book on 5% of cases and 5/7 on 15%, achieved then-best results on BookSum whole-book summarization, and its summaries also supported NarrativeQA question answering.

## Practical use

Offers a method reference for hierarchical long-document summarization and scalable human oversight, especially for tracing summary content and reducing the burden of reading full texts during evaluation.

## Evidence and limitations

Only a minority of summaries reached scores close to human-written summary quality, so it cannot be described as achieving overall human-level performance. Whole-book summarization results do not constitute evidence that the general AI alignment problem is solved.

[Source](https://openai.com/index/summarizing-books)
