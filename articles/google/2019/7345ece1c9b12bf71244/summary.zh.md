---
article_id: 7345ece1c9b12bf71244
source_content_hash: f1927f9d81e857f12cd84729da5e2c52fd1c85372e0212f17f604fea6d7b5382
generated_at: '2026-11-16T11:12:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f1927f9d81e857f12cd8
source_anchor: Maintaining separate replay buffers for agent experience and expert
  demonstrations allows us
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:37+00:00'
  source_content_hash: f1927f9d81e857f12cd84729da5e2c52fd1c85372e0212f17f604fea6d7b5382
  reading_scope: full_text
---

# R2D3利用专家演示解决困难探索任务

博客提出R2D3，将多个actor的经验与专家演示分别存入、分别优先采样的回放池，学习者按演示比例ρ同时取批，以5步double Q-learning和dueling架构训练。Hard Eight是部分可观测、程序化生成且初始条件多变的3D长序列稀疏奖励任务；补充实验中，Remember Sensor改用动作重复4和旧LSTM状态后表现出合理行为，Throw Across将演示增至130条后所有随机种子完成任务，Wall Sensor Stack则在修复环境漏洞后学会正确堆叠。

**阅读价值：**为演示辅助强化学习的回放采样、循环网络训练及困难探索任务诊断提供具体设计；额外实验也提示应检查演示成功率和环境漏洞。

**证据与限制：**结果限于该仿真套件和博客所列设置；“合理行为”未给量化指标，Throw Across依赖对低成功率演示的扩充，不能据此推断其他任务或现实环境的效果。

[原文](https://deepmind.google/blog/making-efficient-use-of-demonstrations-to-solve-hard-exploration-problems)
