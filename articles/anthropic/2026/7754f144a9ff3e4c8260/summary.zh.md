---
article_id: 7754f144a9ff3e4c8260
source_content_hash: 609c034504a9157c48cb98dc5426205840ac2e24a92c65071612ad30e5444020
generated_at: '2026-11-13T15:24:30+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 609c034504a9157c48cb
source_anchor: Across the five models, 14 distinct schemes were broken at full strength,
  but
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:24:30+00:00'
  source_content_hash: 609c034504a9157c48cb98dc5426205840ac2e24a92c65071612ad30e5444020
---

# CryptanalysisBench：大语言模型密码分析能力评测报告

报告提出覆盖六类密码原语的191项任务，主要取自四项NIST标准化竞赛，分为49项已有实用攻击的Tier 1、142项缺乏已知高效攻击的Tier 2，并设置挑战集；智能体读取源码，在隔离容器中参与形式化安全游戏，提交脚本后以新随机实例验证，统计判别游戏要求20次至少成功17次。五个模型在探索与攻击验证各限两小时、两次独立运行任一次成功即计入的条件下，Tier 1成功率为65.3%至85.7%，Tier 2按任一版本成功计覆盖24至61种算法；五模型合计攻破14种完整强度方案，其中仅SpoC与KINDI属于设计缺陷，分别涉及密钥恢复与安全证明错误，作者称此前未见公开报告，其余为两种规范缺漏和十种实现错误。Mythos 5在延长预算实验中将Tier 1成功数从42提高至47，增益主要来自完成实现与计算；AIMer案例中没有模型复现参考研究的核心消元框架，说明识别弱点、实现攻击与重建前沿方法仍有差距。

**阅读价值：**可为候选密码方案部署前的自动化压力测试，以及模型密码分析能力的持续评估提供参考；形式化验证、轨迹审计和设计缺陷、规范缺漏、实现错误、缩参伪影的分类，有助于判断成功案例究竟证明了什么，并分析时间预算与执行能力的影响。

**证据与限制：**报告为预印本，评测主要覆盖预算内可执行的攻击，不能据此推断模型已能普遍攻破生产密码标准。缩参可能引入人为缺陷，其结果通常不能外推至完整方案；参考实现保留了原有错误，Tier 1又存在训练记忆混杂，轨迹审计不能证明独立发现。结果受硬件、运行预算、API吞吐及随机性影响，未成功也不构成安全证明。

[原文](https://arxiv.org/pdf/2607.18538)
