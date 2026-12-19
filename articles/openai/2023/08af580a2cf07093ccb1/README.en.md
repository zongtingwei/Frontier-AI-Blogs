# Using GPT-4 for content moderation

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-15

OpenAI's blog describes using GPT-4 for both content policy drafting and moderation judgments: experts write a policy and label a small set of examples as a golden set, GPT-4 reads the policy and labels the same dataset, and its judgments and rationales are compared against human labels to revise the policy iteratively until satisfactory. The refined policy is then converted into a classifier for large-scale deployment, or GPT-4 can be used to predict labels for fine-tuning smaller models on massive data volumes. OpenAI reports this workflow shortened policy development and customization cycles from months to hours, improved label consistency, and reduced psychological burden on human moderators.

## Practical use

For trust-and-safety practitioners and platform operators, it presents a replicable policy-iteration workflow for content moderation. Teams with OpenAI API access can build AI-assisted moderation systems to update policies quickly, improve label consistency, and let humans focus on complex edge cases.

## Evidence and limitations

OpenAI reports GPT-4's labeling quality approaches that of lightly trained human moderators but remains below that of experienced, well-trained ones. Model judgments may carry biases introduced during training, so outputs require ongoing human-in-the-loop monitoring, verification, and correction.

[Source](https://openai.com/index/using-gpt-4-for-content-moderation)
