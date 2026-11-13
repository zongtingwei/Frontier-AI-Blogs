---
article_id: 23e8ac3f97dad8c18289
source_content_hash: ea9eac04081bffd019bf97e98fb0de5180399b97328031362dcfd317c23a989d
generated_at: '2026-11-13T06:12:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3ea45c22a2143c
source_anchor: In all four environments, group outcomes were worse when each user
  delegated to their own agent
validation: schema, Chinese text, exact source anchor, source version
---

# 一起反而更差：多用户、多智能体团队的性能如何失效

研究构建四类共享资源的模拟环境，比较单一协调者与分别代表不同用户的智能体团队，发现四种环境中后者的群体表现均较差，并发布其中三种环境组成 MAMUBench。失败包括行动迟滞、覆盖他人请求及无依据描述他人意愿；缓解措施具有场景差异，预算任务受益于明确优先级的负责人，而联合下单更受益于提交前强制读取待收消息。

**阅读价值：**为共享预算、代码库和订单系统的设计提供参考，提示评估应同时检查总体收益、用户授权和消息处理顺序。

**证据与限制：**结果来自模拟用户和构造任务，不能直接外推所有真实团队；群体得分未充分计入未经同意修改他人工作的代价，部分行为判定由模型完成。

[原文](https://alignment.anthropic.com/2026/worse-together)
