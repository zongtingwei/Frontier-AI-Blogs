---
article_id: a9b0164f5709f7e7a846
source_content_hash: 0af8524da2f96c7886c9d370aa95412554c9d1de63a377a32fc719923c78653f
generated_at: '2026-12-11T03:18:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0af8524da2f96c7886c9
source_anchor: matches fixed-period polling at 95% success while cutting the Cognition-Sys2
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:41+00:00'
  source_content_hash: 0af8524da2f96c7886c9d370aa95412554c9d1de63a377a32fc719923c78653f
  reading_scope: full_text
---

# Hy-Embodied-Apexio-1.0：常开感知分层具身智能体技术报告

报告介绍腾讯 Robotics X 与 Hy 团队的分层具身架构 Hy-Embodied-Apexio-1.0。按需认知层由 Cognition-Sys2 负责慢速深思规划、Cognition-Sys1 将子目标与当前场景对齐为缓存于控制环外的目标 token；常开 PerAction 核（≥15 Hz）在单个 latent Mixture-of-Transformers 主干中统一目标盲感知、目标条件动作与进度估计、以及动作条件且目标隔离的后果预测专家，预测偏差或子目标完成才唤醒认知。模型家族在约 30.6k 有效小时的跨本体机器人与人类数据上预训练。连续真实茶室任务中，事件驱动唤醒在 95% 成功率下将 Cognition-Sys2 输入 token 量降低 74%，空场景待机误唤醒仅 5%；动作延迟 7.8–28.1 ms。RoboTwin 2.0 上旗舰 m 档配合生成式 Cognition-Sys2 达 79.4% 平均成功率，真实机器人操作成功 83.3%，比 π0.5 高 16.6 个百分点。报告同时列出局限：导航子任务较弱（平均 42.5%）、未实现反射执行层、预训练缺少触觉/力感知、连续操作评测仅限单一茶室场景。

**阅读价值：**提供分层具身系统（快慢认知解耦、缓存目标 token、目标隔离后果预测、事件驱动唤醒）的完整设计与训练配方、消融和真实机器人评测，可用于研究连续自主机器人架构设计、跨层级接口选择以及延迟-成本权衡的参考实现。

**证据与限制：**评测基于官方报告：连续操作仅在一个真实茶室场景、20 次标准试验与 3 次 30 分钟会话；基线使用不同底层执行器，异常为自然发生而非受控注入；RoboTwin 2.0 为仿真基准；导航子任务独立测试表现较弱；多数通用结论依赖 1.0 版本具体实现，部分能力（反射触发、内在目标、对话）报告声明尚未实现。

[原文](https://arxiv.org/pdf/2612.13810)
