---
article_id: 6c478793ad50e2d4bb92
source_content_hash: e0c3f28762543c4d712af03626df49ec3a11ba3350f216f5a5ad8297b54fda39
generated_at: '2026-12-11T03:01:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e0c3f28762543c4d712a
source_anchor: the assisted group finds 50% more flaws than the control group
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:01:53+00:00'
  source_content_hash: e0c3f28762543c4d712af03626df49ec3a11ba3350f216f5a5ad8297b54fda39
  reading_scope: full_text
---

# AI撰写批评意见帮助人类发现摘要缺陷

OpenAI官方博客介绍用监督学习训练“批评写作”模型，对短故事、维基百科等文本的主题式摘要指出缺陷。人类评估实验中，看到8条模型批评的评估者比无辅助对照组多发现约50%的摘要缺陷；对刻意误导性摘要，发现目标缺陷的比例从27%升至45%。更大模型更擅长自我批评，且能利用自我批评直接改进输出，但模型“辨别有缺陷”与“写出可理解批评”之间存在未随规模缩小的差距。

**阅读价值：**了解AI辅助人类评估的早期实验设计与量化效果，以及批评写作能力随模型规模的变化，可用于研究对齐中人类反馈辅助方法的参考。

**证据与限制：**主题式摘要对人类并非困难任务，评估仅需约10分钟，结果不能直接推广到人类难以评估的复杂任务；辨别与批评能力的差距在所测规模内未缩小。

[原文](https://openai.com/index/critiques)
