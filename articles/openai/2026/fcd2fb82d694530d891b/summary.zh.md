---
article_id: fcd2fb82d694530d891b
source_content_hash: 19b82fd8794cfd2928c662f822b943f3aafdab8d49e62064edcf5cfb68507c51
generated_at: '2026-11-13T15:24:52+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 19b82fd8794cfd2928c6
source_anchor: Removing additional task context substantially reduced performance
  at every reasoning effort,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:24:52+00:00'
  source_content_hash: 19b82fd8794cfd2928c662f822b943f3aafdab8d49e62064edcf5cfb68507c51
---

# LifeVal：评估个性化生活任务中的智能体能力

报告提出LifeVal，以时间使用调查和数字助手支付意愿确定生活任务优先级：3837人完成问卷，筛查后保留1826人，形成148类活动的采集分布，约1.7万亿美元是对假想完美助手的美国年度支付意愿估算，并非实际收入或已实现收益。最终评测包含169项任务，由具备实际经验的作者提供去标识化对话、记忆、参考文件和个人情境，经至少三轮人工审核后，在模拟应用环境中测试GPT-5.2、5.4、5.5、5.6及GPT-6 Astra；评分器核对回复、产物和后台状态变化，另行检查环境作弊，三十条运行记录上的人类与自动评分相关系数为0.864。报告观察到后续模型总体得分提高，但错误信息与建议持续存在，Astra更多出现必要操作未完成或无法核实信息；个性化消融显示，删除额外任务情境明显降低表现，删除历史对话影响较小，而将额外情境移入历史对话后，对应评分项达标率由55.8%降至41.5%，提示检索和运用历史信息仍是瓶颈，且检查过的部分成功案例可从其他来源取得信息，不能证明模型真正读取了对话内容。

**阅读价值：**为个人助手评测提供可复用的任务设计思路：将用户情境、明确评分项、实际产物和环境状态变化结合，并通过信息移除与位置迁移实验区分任务执行能力和历史信息利用能力。

**证据与限制：**支付意愿调查以美国英语受访者为主，依赖对完美助手的假设和自报估值，不能直接推算真实市场需求。自动评分的人类验证仅覆盖三十项任务的GPT-5.5运行记录；浏览缓存未冻结，跨次结果可能变化。所给文本未呈现主结果图的具体分数，不能补推各模型成绩；时间使用数据年份在正文与限制部分的表述也不一致。

[原文](https://arxiv.org/pdf/2611.06687)
