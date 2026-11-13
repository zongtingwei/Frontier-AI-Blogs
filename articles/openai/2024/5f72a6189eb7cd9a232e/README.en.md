# Indeed uses OpenAI to deliver contextual job matching to millions of job seekers

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-08-15

Indeed added GPT-generated personalized explanations to Invite to Apply, describing why a candidate's experience matches a job, and reduced scaling costs via data augmentation, human annotation, and fine-tuning a smaller model. The company reports the fine-tuned model maintained similar performance with 60% fewer tokens, with staged experiments scaling to nearly 20 million messages daily; versus the traditional version, application starts rose 20% and a metric called downstream success rose 13%.

## Practical use

Demonstrates adding explanatory text on top of existing recommendation algorithms, and balancing business impact and inference cost through A/B testing, annotated evaluation, and model fine-tuning.

## Evidence and limitations

Results are company-reported; the article does not fully define downstream success or provide statistical details, the 13% gain cannot be read as a 13% increase in hires, and results apply only to the described recommendation experiment.

[Source](https://openai.com/index/indeed)
