---
article_id: 35bdeddf64c65a3a524f
source_content_hash: 5d0d8697b314c60c6a82b9ac90fb7cc5169051b57317d03b8b5329d5c60b0adc
generated_at: '2026-11-16T11:12:19+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5d0d8697b314c60c6a82
source_anchor: Today, we’re thrilled to report that open sourcing is complete and
  the entire codebase
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:19+00:00'
  source_content_hash: 5d0d8697b314c60c6a82b9ac90fb7cc5169051b57317d03b8b5329d5c60b0adc
  reading_scope: full_text
---

# MuJoCo 物理模拟器完成开源

继2021年10月宣布收购并免费开放 MuJoCo 后，博客当时报告整个代码库已在 GitHub 开源，强调其复杂机制建模、可读且可移植的高性能代码、易扩展性和详细文档。MuJoCo 是无动态内存分配的 C 库；当时测试使用 AMD Ryzen 9 5950X 和 Windows 10，并向执行器注入控制噪声。近期路线包括批量多线程模拟、大场景内存改进、增量编译器、Unity 渲染及解析与有限差分物理导数。

**阅读价值：**可用于机器人与物理模拟项目的代码审阅、二次开发和社区协作，并据此评估性能优化方向及当时计划支持的功能。

**证据与限制：**博客未列出两项常见模型的具体基准数值，且测试仅对应指定硬件、系统和 testspeed 设置；Python GIL 对批量多线程性能的限制及路线图功能在当时仍待解决或实现。

[原文](https://deepmind.google/blog/open-sourcing-mujoco)
