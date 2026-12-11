# AI-written critiques help humans notice flaws

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-13

OpenAI's official blog describes a 'critique-writing' model trained with supervised learning to point out flaws in topic-based summaries of texts such as short stories and Wikipedia articles. In human evaluation experiments, evaluators shown 8 model-generated critiques found about 50% more summary flaws than an unassisted control group; for deliberately misleading summaries, the rate of finding the target flaw rose from 27% to 45%. Larger models are better at self-critiquing and can use self-critiques to directly improve their outputs, but there remains a gap between models' ability to 'detect flaws' and to 'write understandable critiques' that does not shrink with scale.

## Practical use

Illustrates early experimental design and quantified effects of AI-assisted human evaluation, and how critique-writing ability changes with model scale, serving as a reference for human-feedback assistance methods in alignment research.

## Evidence and limitations

Topic-based summarization is not a hard task for humans and evaluations took only about 10 minutes, so results may not extend to complex tasks humans find hard to evaluate; the gap between detection and critique ability did not narrow at the scales tested.

[Source](https://openai.com/index/critiques)
