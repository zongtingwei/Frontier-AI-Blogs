# Self-critiquing models for assisting human evaluators

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8c63b209f0e1b4c7f5b53ef652b7112dec4a80d9423bd417261d789155dac64d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

An OpenAI technical report uses supervised fine-tuning via behavioral cloning to train large language models to jointly perform topic-based summarization and critique writing, critiqueability judgments, critique usefulness judgments, and revision. Training data covers over 6,000 topic queries and summaries (based on 2,000+ short stories, Wikipedia, and web articles), plus four synthetic tasks with ground truth (arithmetic, 3-SAT, alphabetical sorting, and RACE). Human evaluation showed that labelers assisted by model critiques found roughly 50% more flaws, and the rate of finding planted flaws in deliberately misleading answers rose from 27±5% to 45±5%; larger models produced more useful self-critiques and could improve their own answers using critiques, but only at larger scales. The report also proposes a generator-discriminator-critique (GDC) gap framework and finds the critique-discrimination (CD) gap does not shrink with scale, suggesting models retain relevant knowledge they cannot express in words.

## Practical use

Provides empirical methods and data for scalable oversight research: the public critique, revision, and usefulness annotation datasets can be reused to design AI-assisted human evaluation experiments, and the GDC gap framework estimates the potential of critique signals as training signals without actual training. The report's negative results (e.g., naive 2-step debate not outperforming direct RLHP) are useful for method selection.

## Evidence and limitations

Topic-based summarization is not hard for humans and lacks objective ground truth, so evaluation relies on subjective labeler judgments with risks of misjudgment and nitpicky critiques. Models were only supervised fine-tuned without RL; positive scaling trends are not guaranteed to be general and are inconsistent on synthetic tasks, and results may not transfer to real tasks where human evaluation is harder.

[Source](https://arxiv.org/pdf/2206.05802)
