---
article_id: 2debdd27b31ac729dfc7
source_content_hash: 0dffaeef5df3073c592e27e812fddfce2b61d6ea77249d0b371dcfd36691a713
generated_at: '2026-11-13T15:48:12+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 0dffaeef5df3073c592e
source_anchor: We present a scalable self‐play algorithm for leveraging
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:48:12+00:00'
  source_content_hash: 0dffaeef5df3073c592e27e812fddfce2b61d6ea77249d0b371dcfd36691a713
---

# GPT-Red：通过大规模自博弈训练自动红队与提升提示注入防御

报告介绍以 GPT-5.5 初始化的自动红队模型 GPT-Red，通过自博弈强化学习与多个防御模型共同训练，将既有能力任务转成对抗环境，覆盖直接及间接提示注入、图像输入和安全拒绝测试；攻击者只能修改指定低权限内容，由程序与模型检查约束，防御者则因抵抗攻击并完成原任务获得奖励，多防御模型训练用于减少攻击策略趋同。官方评测显示，同等查询预算下，利用交互反馈迭代的攻击优于独立采样；在以 GPT-5.1 为防御者的留出 IPI 挑战场景中，GPT-Red 的平均攻击成功率高于 GPT-5.5 基线及人类参赛攻击，在十个内部数据外泄测试中也能继续解决基线停滞的较难任务。报告将其生成的攻击用于 GPT-5.6 训练，留出数据集、领域和攻击的防御成功率分别为56.1%、89.1%和72.0%，间接注入红队评测的攻击成功率低于4%，伪造思维链测试的鲁棒性由 GPT-5.1 的5.2%升至95.9%；这些结果限于报告设定，不能说明全面超过人类红队或已经解决提示注入。

**阅读价值：**可为安全研究提供自适应红队训练、查询预算比较及泛化评估的设计参考，尤其适合区分留出攻击、留出任务分布和整类领域的防御效果，并将抵抗攻击与完成正常任务共同纳入训练目标。

**证据与限制：**结果来自官方报告，部分基准接近训练生成分布，且存在标签噪声、任务歧义和奖励噪声；部分红队评测未启用系统级缓解措施，攻击成功率不能直接等同实际部署风险。多模态、多轮攻击及内容政策越狱的训练覆盖较少；报告虽提出检查过度拒绝，但未给出对应量化结果，也未披露精确训练算力。

[原文](https://cdn.openai.com/pdf/gpt-red-automated-red-teaming-via-self-play-at-scale.pdf)
