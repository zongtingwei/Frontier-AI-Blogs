---
article_id: 9de9666d511a8697c912
source_content_hash: 3d81e1bf7591962d95d7781e4ed167c12b57073045a36bac8dd55686880f2e5f
generated_at: '2026-12-13T12:36:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3d81e1bf7591962d95d7
source_anchor: If you optimize below 1487 cycles, beating Claude's best performance
  at launch, email us
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:37+00:00'
  source_content_hash: 3d81e1bf7591962d95d7781e4ed167c12b57073045a36bac8dd55686880f2e5f
  reading_scope: full_text
---

# 设计抗AI技术招聘测试：Anthropic性能工程笔试的三次迭代

Anthropic性能工程团队自2024年初起使用模拟加速器上的代码优化笔试评估候选人，约1000名候选人完成测试并支撑了多数团队成员的招聘。随着Claude Opus 4和Opus 4.5相继在限时内达到甚至超过最优人类候选人的成绩，作者对笔试做了三次改版，最终转向用极受限指令集的非典型优化谜题，让人类推理仍有优势。官方同时公布原版笔试为开放挑战：人类在无限时间下最优成绩仍优于模型，成绩低于1487周期（Claude发布时最佳成绩）可提交应聘。

**阅读价值：**为招聘和评测设计者提供应对AI提升的具体策略：长时限问题、排除模型已有大量训练数据的常见题型、要求候选人自建调试工具等做法均有实际案例支撑；公布的基准数字（2164至1363周期的模型成绩）可用于对比优化水平。

**证据与限制：**结论基于单一岗位（性能工程）和单一模拟环境，非通用评测原则；模型成绩来自官方自建的test-time compute harness，时限与运行条件各有不同，不可直接比较；新版笔试只有早期结果，长期有效性尚未验证；开放挑战的达标线是低于1487周期，而非超越1363周期（1363为Claude Opus 4.5在改进版harness中的成绩）。

[原文](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
