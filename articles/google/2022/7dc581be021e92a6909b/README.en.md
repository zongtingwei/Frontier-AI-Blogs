# GopherCite: Teaching Language Models to Support Answers with Verified Quotes

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-03-16

GopherCite uses Google Search to find web pages and quote specific passages supporting factual claims, responding "I don't know" when it cannot produce a well-supported answer. It was trained through supervised learning and RLHP based on human preferences. In a paid user study, approximately 80% of its answers to fact-seeking questions and 67% of its answers to Reddit explanation-seeking questions were judged correct and satisfactorily supported. Allowing abstention substantially improved performance on the questions it chose to answer. However, it often still fell for adversarial questions designed to elicit online fictions or misconceptions.

## Practical use

The work demonstrates a design combining specific evidence citations with explicit abstention and uses human evaluation to distinguish answer plausibility, evidentiary support, and truthfulness, informing research on factual assistants.

## Evidence and limitations

Evidence citation is only one part of a safety strategy, and a supported claim is not necessarily true. Single-shot replies struggle to clarify context, prompting the authors to propose future dialogue-based clarification. The user-study results and system descriptions reflect the reported experiments and do not establish general reliability.

[Source](https://deepmind.google/blog/gophercite-teaching-language-models-to-support-answers-with-verified-quotes)
