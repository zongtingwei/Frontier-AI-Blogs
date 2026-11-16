---
article_id: 82ca6dae38ccc6244e06
source_content_hash: 692b2b5b01e841a5f6ba78b89965523617c7ae738bf20b27a5c5168876ad381e
generated_at: '2026-11-16T07:27:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 692b2b5b01e841a5f6ba
source_anchor: CL-bench contains 500 complex contexts, 1,899 tasks, and 31,607 verification
  rubrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:26+00:00'
  source_content_hash: 692b2b5b01e841a5f6ba78b89965523617c7ae738bf20b27a5c5168876ad381e
  reading_scope: full_text
---

# 腾讯混元发布 CL-bench：语言模型从上下文学习仍远未达标

腾讯混元团队介绍 CL-bench，一个考察语言模型能否从上下文学习新知识并正确应用的基准，含 500 个复杂上下文、1,899 个任务、31,607 条验证标准，覆盖领域知识推理、规则系统应用、程序性任务执行、经验发现与模拟四类场景。评测十个前沿模型显示平均解决率仅 17.2%，最好的 GPT-5.1 (High) 为 23.7%；无上下文时 GPT-5.1 只能解决不到 1% 任务，说明数据无污染。主要失败模式是忽略或误用上下文，归纳式任务成功率常低于 10%。

**阅读价值：**可用于了解上下文学习能力的评测方法和当前前沿模型的真实短板，为模型选型、数据构造和基准设计提供参考；基准、代码与数据均已开源，可直接复现评测。

**证据与限制：**数据来自团队自建基准与官方评测，结果基于特定任务设计和三次运行均值，不一定代表其他任务类型或实际部署场景中的表现；提升推理努力对不同模型效果不一，博客未给出改进方案。

[原文](https://hunyuan.tencent.com/blog/100025)
