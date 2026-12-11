---
article_id: 6c478793ad50e2d4bb92
source_content_hash: e0c3f28762543c4d712af03626df49ec3a11ba3350f216f5a5ad8297b54fda39
source_summary_hash: 4ef7a7ba1ac7049be5d0ebba64b00a384be0651ab204c68c5fe4c55cd3257329
generated_at: '2026-12-11T03:02:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the assisted group finds 50% more flaws than the control group
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: 1a748cb7d3a1d23971eb55b665fb8a31e5f60743d09cb5cf39d5074910b2d223
---

# AI-written critiques help humans notice flaws

OpenAI's official blog describes a 'critique-writing' model trained with supervised learning to point out flaws in topic-based summaries of texts such as short stories and Wikipedia articles. In human evaluation experiments, evaluators shown 8 model-generated critiques found about 50% more summary flaws than an unassisted control group; for deliberately misleading summaries, the rate of finding the target flaw rose from 27% to 45%. Larger models are better at self-critiquing and can use self-critiques to directly improve their outputs, but there remains a gap between models' ability to 'detect flaws' and to 'write understandable critiques' that does not shrink with scale.

## Practical use

Illustrates early experimental design and quantified effects of AI-assisted human evaluation, and how critique-writing ability changes with model scale, serving as a reference for human-feedback assistance methods in alignment research.

## Evidence and limitations

Topic-based summarization is not a hard task for humans and evaluations took only about 10 minutes, so results may not extend to complex tasks humans find hard to evaluate; the gap between detection and critique ability did not narrow at the scales tested.

[Source](https://openai.com/index/critiques)
