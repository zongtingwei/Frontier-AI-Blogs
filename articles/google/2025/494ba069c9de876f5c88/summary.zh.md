---
article_id: 494ba069c9de876f5c88
source_content_hash: e019ee7017cc6447333727585df9354aa9e5b7d2827b63e4984e4fdfbf436799
generated_at: '2026-11-16T15:42:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e019ee7017cc64473337
source_anchor: we conducted an exploratory randomized controlled trial (RCT) with
  𝑁 = 165 students across
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:40+00:00'
  source_content_hash: e019ee7017cc6447333727585df9354aa9e5b7d2827b63e4984e4fdfbf436799
  reading_scope: full_text
---

# LearnLM 技术报告：英国课堂 AI 辅导的探索性随机对照试验

该报告介绍 Google 与 Eedi 于2025年5月至6月在英国五所中学开展的探索性随机对照试验（N=165名9-10年级学生），评估面向教学法微调的生成式 AI 模型 LearnLM（基于 Gemini 2.0 Flash 微调）在 Eedi 数学平台聊天辅导中的安全性与有效性。17名专家导师监督 LearnLM 的全部 3,617 条草拟消息，可批准、编辑或重写；76.4%（74.4%完全批准）的消息获零或极少修改，事后审计未发现有害内容，仅5条（0.1%）存在事实错误。采用贝叶斯回归分析三项学习结果：二次答题正确率上 LearnLM 为93.0%，与人类导师（91.2%）相当且远高于静态提示（65.4%）；误解消除率95.4%对94.9%；知识迁移上 LearnLM 组66.2%高于人类导师组60.7%，相差5.5个百分点（93.6%后验概率）。导师访谈称赞其苏格拉底式提问，但需人工调节节奏与社会情感细节。非正式模拟显示导师并发会话从2.3增至3.5。

**阅读价值：**展示了在真实课堂中以人监督 AI 辅导的实验设计与安全审计流程，包括完整系统提示词（附录D）、导师编辑分类和贝叶斯分析方法，可为设计类似 AI 辅导系统或课堂对照试验的研究者提供可参照的方案与基准数据。

**证据与限制：**该试验为探索性、小样本（165名学生、五所学校、仅数学学科），LearnLM 消息全程受专家导师监督，结果不能直接外推至无监督部署；知识迁移优势的95%可信区间包含0（–1.4%至+12.4%）；无法严格测量导师吞吐量，成本效率来自事后模拟；试验仅覆盖七周的即时结果，未测量长期累积效应，且报告明示结果对历史、文学等解释性学科的推广证据有限。

[原文](https://storage.googleapis.com/deepmind-media/LearnLM/learnLM_nov25.pdf)
