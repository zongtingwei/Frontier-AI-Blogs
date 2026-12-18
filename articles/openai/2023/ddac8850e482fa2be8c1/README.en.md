# New AI classifier for indicating AI-written text

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-01-31

OpenAI trained a classifier to distinguish human-written from AI-written text by fine-tuning a language model on paired datasets of human text and AI text from multiple providers on the same topics. In official evaluations on an English challenge set, it correctly identified only 26% of AI-written text while falsely flagging 9% of human-written text as AI-generated; reliability improved with longer texts. OpenAI explicitly stated it should not be the primary basis for judgment and discontinued the tool on July 20, 2023 due to low accuracy.

## Practical use

Helps readers understand the actual accuracy and false-positive rates of AI text detection tools at the time, along with specific failure cases such as short texts, non-English text, and code, serving as a reference for evaluating the limitations of such detectors.

## Evidence and limitations

The classifier was highly unreliable on texts under 1,000 characters, recommended only for English text, could falsely flag human text with high confidence, and AI text could evade detection through editing. It was taken offline on July 20, 2023 due to low accuracy and should not be treated as a currently available product.

[Source](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text)
