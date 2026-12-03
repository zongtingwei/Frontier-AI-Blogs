---
article_id: 47fc1072e849c2a93c86
source_content_hash: eeef9a1e386db620d007f3c45eab3e84ebb6cd6b56f958c4f39cfff2d8526ced
source_summary_hash: 4fd283b0e464d3a78d6a9140cc5609c8ae3bbe123793bf66478d1f7b488a6a92
generated_at: '2026-12-03T02:38:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: critiques written by our models help humans find flaws in summaries
  that they would have otherwise missed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:38:50+00:00'
  input_hash: b5f50a476b86661f7e65319fb02d8d519d4d34e5ce826b6f036004136682a42b
---

# Self-critiquing models for assisting human evaluators

An OpenAI technical report uses supervised fine-tuning via behavioral cloning to train large language models to jointly perform topic-based summarization and critique writing, critiqueability judgments, critique usefulness judgments, and revision. Training data covers over 6,000 topic queries and summaries (based on 2,000+ short stories, Wikipedia, and web articles), plus four synthetic tasks with ground truth (arithmetic, 3-SAT, alphabetical sorting, and RACE). Human evaluation showed that labelers assisted by model critiques found roughly 50% more flaws, and the rate of finding planted flaws in deliberately misleading answers rose from 27±5% to 45±5%; larger models produced more useful self-critiques and could improve their own answers using critiques, but only at larger scales. The report also proposes a generator-discriminator-critique (GDC) gap framework and finds the critique-discrimination (CD) gap does not shrink with scale, suggesting models retain relevant knowledge they cannot express in words.

## Practical use

Provides empirical methods and data for scalable oversight research: the public critique, revision, and usefulness annotation datasets can be reused to design AI-assisted human evaluation experiments, and the GDC gap framework estimates the potential of critique signals as training signals without actual training. The report's negative results (e.g., naive 2-step debate not outperforming direct RLHP) are useful for method selection.

## Evidence and limitations

Topic-based summarization is not hard for humans and lacks objective ground truth, so evaluation relies on subjective labeler judgments with risks of misjudgment and nitpicky critiques. Models were only supervised fine-tuned without RL; positive scaling trends are not guaranteed to be general and are inconsistent on synthetic tasks, and results may not transfer to real tasks where human evaluation is harder.

[Source](https://arxiv.org/pdf/2206.05802)
