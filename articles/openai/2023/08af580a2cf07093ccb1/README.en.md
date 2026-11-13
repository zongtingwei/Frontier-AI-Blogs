# Using GPT-4 for content moderation

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-15

The article describes an iterative process using GPT-4 to assist content moderation: experts first label a small set of canonical examples per policy, the model labels independently without seeing the answers, and human-model disagreements are used to surface rule ambiguities and revise policies. The refined policy can then be used for classification at scale, and GPT-4's predictions can fine-tune smaller models. OpenAI says this can shrink policy iteration from months to hours while improving label consistency and reducing humans' exposure to harmful content.

## Practical use

Gives moderation teams an actionable policy-testing method, especially for clarifying boundary rules via disagreement samples and concentrating human effort on complex cases.

## Evidence and limitations

The efficiency and consistency gains are officially reported, without sample sizes, controlled experiments, or error rates in the text; model judgments may carry training biases and still require ongoing human monitoring, verification, and revision.

[Source](https://openai.com/index/using-gpt-4-for-content-moderation)
