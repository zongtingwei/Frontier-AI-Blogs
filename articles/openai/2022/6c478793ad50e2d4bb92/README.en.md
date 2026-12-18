# AI-Written Critiques Help Humans Notice Flaws

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-13

OpenAI trained critique-writing models with supervised learning to point out flaws in topic-based summaries of texts such as short stories and Wikipedia articles. In experiments, evaluators who saw 8 model critiques found about 50% more summary flaws than an unassisted control group; for summaries with deliberately planted misleading flaws, detection rose from 27% to 45%. The blog also reported that larger models are better at critiquing themselves and can use this to improve their own outputs, but models are better at recognizing flaws than expressing critiques, and this gap did not shrink with scale.

## Practical use

Shows how AI critiques can boost humans' ability to evaluate AI outputs, and how self-critique ability scales with model size; useful for designing assistive approaches to human oversight of AI.

## Evidence and limitations

These are experimental results from the time: topic-based summarization was not a hard task for humans (evaluating a summary took about 10 minutes), and the critique-recognition gap was unresolved. Results are limited to this summarization task and were not validated on harder tasks.

[Source](https://openai.com/index/critiques)
