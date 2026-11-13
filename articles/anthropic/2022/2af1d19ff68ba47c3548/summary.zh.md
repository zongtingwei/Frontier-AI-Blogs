---
article_id: 2af1d19ff68ba47c3548
source_content_hash: 0040dced3445c6ea397fc96d18670123c944c5c2aafec6943d7f7f764f9c2585
generated_at: '2026-11-13T15:40:26+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 0040dced3445c6ea397f
source_anchor: we find that rejection sampling (RS) makes it particularly difficult
  to red team our language models.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:40:26+00:00'
  source_content_hash: 0040dced3445c6ea397fc96d18670123c944c5c2aafec6943d7f7f764f9c2585
---

# 语言模型红队测试报告：安全干预、规模效应与评估局限

报告由324名美国众包参与者开展开放式多轮对话测试，收集并发布38,961次红队攻击，比较27亿、130亿和520亿参数模型在普通语言模型、HHH提示、拒绝采样及人类反馈强化学习（RLHF）四种设置下的表现；每轮让参与者比较两个回复的危害程度，并以攻击者0至4分自评和整段对话中的最低无害性评分衡量结果。自动评分显示，RLHF模型随规模增大更难被攻破，其余设置未呈现明确规模趋势，但攻击者自评没有显示清晰的规模效应；HHH提示与普通模型差异不明显，拒绝采样总体较难被攻破，却可能通过回避回答实现，且所有安全干预仍存在有害输出。研究结合混合效应模型控制参与者能力、攻击意图和平台差异，并用嵌入可视化及千条对话复核分析危害类别，发现歧视、冒犯、暴力及非暴力不道德行为等问题，同时记录内容预警、预览跳过和社会支持等参与者保护措施，但评分一致性有限，数据也未覆盖全部风险。

**阅读价值：**可作为设计多轮对话安全评估的研究参考：同时记录人工判断与自动评分，控制参与者差异，检查平均改善之外的残余失败。公开数据可用于研究危害分类、评估安全干预及探索半自动红队方法，报告也提供参与者保护和数据发布权衡的具体依据。

**证据与限制：**结果限于当时测试的对话助手及众包设置，不能直接推广到其他应用或证明系统完全安全。约80%的攻击来自约15%的参与者，专业知识未获确认，部分数据重复且风险覆盖不完整；四名评分者的Fleiss’s Kappa为0.32，二值化后为0.49。自动评分存在噪声，RLHF又以偏好模型评分为优化目标，因此需结合人工结果解读；个人信息过滤也可能遗漏，无害性评分模型未公开。

[原文](https://arxiv.org/pdf/2209.07858)
