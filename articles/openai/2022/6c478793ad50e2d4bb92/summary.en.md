---
article_id: 6c478793ad50e2d4bb92
source_content_hash: feb660294ae0b087a81d2755aa3ef5c31ca8fc956a223d16cf53e40af889e335
source_summary_hash: 7471170dad0b5842f557bd8aee0392373fd11e17343890fc560f4afe6f9f0e46
generated_at: '2026-12-18T01:59:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the assisted group finds 50% more flaws than the control group
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:41+00:00'
  input_hash: 3f56c550e06363d3860b735676d95617f14ee01f781643ba52f31727b70d1cb8
---

# AI-Written Critiques Help Humans Notice Flaws

OpenAI trained critique-writing models with supervised learning to point out flaws in topic-based summaries of texts such as short stories and Wikipedia articles. In experiments, evaluators who saw 8 model critiques found about 50% more summary flaws than an unassisted control group; for summaries with deliberately planted misleading flaws, detection rose from 27% to 45%. The blog also reported that larger models are better at critiquing themselves and can use this to improve their own outputs, but models are better at recognizing flaws than expressing critiques, and this gap did not shrink with scale.

## Practical use

Shows how AI critiques can boost humans' ability to evaluate AI outputs, and how self-critique ability scales with model size; useful for designing assistive approaches to human oversight of AI.

## Evidence and limitations

These are experimental results from the time: topic-based summarization was not a hard task for humans (evaluating a summary took about 10 minutes), and the critique-recognition gap was unresolved. Results are limited to this summarization task and were not validated on harder tasks.

[Source](https://openai.com/index/critiques)
