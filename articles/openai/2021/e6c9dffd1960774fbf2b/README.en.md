# Customizing GPT-3 for your application

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-14

This blog introduces fine-tuning GPT-3 with your own data to create a custom version, which can be started with a single command in OpenAI's command-line tool. At the time, OpenAI reported that benefits appear with fewer than 100 examples, with quality tending to improve linearly as examples double, and fine-tuning achieved 2 to 4 times higher accuracy than prompt design on a grade-school math dataset. Customer cases included Keeper Tax (about 500 new training examples weekly, accuracy up from 85% to 93%), Viable (feedback summarization accuracy from 66% to 90%), Sana Labs (60% improvement in generation quality), and Elicit (24% better readability, 17% better accuracy, 33% overall improvement).

## Practical use

Explains when fine-tuning GPT-3 is appropriate, the scale of examples needed to start, and concrete results reported by industry customers at the time, useful for evaluating whether to adopt fine-tuning.

## Evidence and limitations

The customer results were self-reported by the blog at the time without independent verification. Fine-tuning outcomes vary by task and data, so the reported gains do not imply all tasks will achieve similar improvements.

[Source](https://openai.com/index/customizing-gpt-3)
