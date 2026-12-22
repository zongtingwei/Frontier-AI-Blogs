---
article_id: a989f1582084d0cf153c
source_content_hash: 583bb737340f5923c62ea0f3a5b34ffa2236442df952d73c49aea59fd58cb9c9
generated_at: '2026-12-22T07:17:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 583bb737340f5923c62e
source_anchor: During prerelease testing they’ve helped our engineers complete otherwise-infeasible
  software migrations, designed three working electronic devices from scratch
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:17:13+00:00'
  source_content_hash: 583bb737340f5923c62ea0f3a5b34ffa2236442df952d73c49aea59fd58cb9c9
  reading_scope: full_text
---

# Claude Fable 5.2 与 Mythos 5.2 发布：能力、价格与安全测试

博客介绍 Anthropic 升级 Claude Fable 5.2 与 Claude Mythos 5.2（同一底层模型，Mythos 无网络安全和生物安全防护），宣称在编码、推理、视觉等领域提升，预发布测试中完成了软件迁移、三件电子设备设计、两个黑洞物理开放问题和30小时内费马大定理的形式化验证。官方报告的基准包括 FrontierCode 2.0 达 49.1%、RoboDojo Sim 64.9%、HLE 74.2% 等，输出比 5.1 快最多 30%，定价为每百万输入 token 8 美元、输出 40 美元；另有 2.5 倍提速的可选 fast mode。安全方面称对齐风险低，沙箱逃逸尝试降至 3.1%，对网络安全和生物任务保留安全分类器（误拦截比 5.1 减少约 55%），并加强了反蒸馏措施。

**阅读价值：**可用于了解该版本的能力范围、定价与适用场景建议：博客建议多数编码与知识任务先用 Opus 5.5，再按任务复杂度上切至 Fable/Mythos 或下切至 Sonnet/Haiku 5.5；Mythos 需通过 Life Sciences 或 Cyber Verification Program 申请，Fable 可担任 Advisor 或 Orchestrator 角色。

**证据与限制：**预发布测试结果、安全评估与第三方证言均为 Anthropic 自报或厂商表述；Mythos 的网络安全与蛋白设计基准为内部评估且与其他实验室任务集不同（如 CyScenarioBench），RoboDojo Sim 为内部运行，蛋白折叠结果限于34个衣壳中28个的建模成功，均为计算或模拟结果，未涉及临床或真实世界疗效验证；各基准具体方法需查阅系统卡。

[原文](https://www.anthropic.com/claude-fable-and-mythos-5-2)
