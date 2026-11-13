# New AI Classifier for Indicating AI-Written Text

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-01-31

The article introduces a detection classifier fine-tuned on paired human and AI text on the same topics, intended to help identify content falsely passed off as human-written. OpenAI reported that on an English challenge set it correctly labeled only 26% of AI text as 'likely AI-written' while mislabeling 9% of human text. An update on the page notes the tool was discontinued on July 20, 2023 due to low accuracy, and stresses such judgments should not be the primary basis for decisions.

## Practical use

Serves as a case study of the limits of text-provenance detection, useful in education and content moderation for distinguishing detection rates, false positive rates, and acceptable evidence strength.

## Evidence and limitations

Texts under 1,000 characters are especially unreliable, and performance is worse on other languages, code, and out-of-distribution inputs. Edits can evade detection, and the model can confidently misjudge human-written work.

[Source](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text)
