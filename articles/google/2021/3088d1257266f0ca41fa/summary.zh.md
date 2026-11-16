---
article_id: 3088d1257266f0ca41fa
source_content_hash: 93c97d86e6bc62443aa750b49692073f5b80533908c0cfa92eb14a4a7105fb50
generated_at: '2026-11-16T11:12:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 93c97d86e6bc62443aa7
source_anchor: Convexity ensures unique solutions and well-defined inverse dynamics.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:38+00:00'
  source_content_hash: 93c97d86e6bc62443aa750b49692073f5b80533908c0cfa92eb14a4a7105fb50
  reading_scope: full_text
---

# DeepMind 收购 MuJoCo 并开放机器人物理模拟器

博客宣布 DeepMind 收购 MuJoCo，当时先免费提供预编译库，并筹备在宽松许可下完整开源、由社区共同维护。其接触模型通过凸 Gauss 原理求接触力，保证唯一解和明确的逆动力学，可调参数近似多种接触现象；作为二阶连续时间模拟器，它实现完整运动方程，避免为稳定性牺牲物理准确性。核心引擎以纯 C 编写、结果确定，提供场景描述、API、雅可比与惯性矩阵计算，并支持肌腱绕行、肌肉激活和力—长度—速度曲线等生物力学建模。

**阅读价值：**为机器人控制、接触动力学和肌肉骨骼模拟提供可复现实验平台；MJCF 场景组件与 dm_control 使用案例可辅助搭建环境、调试算法和复现仿真。

**证据与限制：**发布时完整代码库仍在筹备开源，不能将公告写成当时已完成全部开放；文中物理现象和演示说明仿真能力，不等于真实机器人或生物实验验证，官方也承认无法立即处理所有社区请求。

[原文](https://deepmind.google/blog/opening-up-a-physics-simulator-for-robotics)
