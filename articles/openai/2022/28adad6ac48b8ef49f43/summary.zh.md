---
article_id: 28adad6ac48b8ef49f43
source_content_hash: 502093ae005f0eced81ebc849601e8efd48c24b34955161fe5b80850988fb5c9
generated_at: '2026-12-19T06:33:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 502093ae005f0eced81e
source_anchor: produces 3D models in only 1-2 minutes on a single GPU
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:13+00:00'
  source_content_hash: 502093ae005f0eced81ebc849601e8efd48c24b34955161fe5b80850988fb5c9
  reading_scope: full_text
---

# Point-E：从文本提示生成3D点云的系统

博客介绍 Point-E，一种从复杂文本提示生成 3D 点云的方法：先用文本到图像扩散模型生成单一合成视图，再用第二个以该图像为条件的扩散模型生成 3D 点云。官方报告该方法在单块 GPU 上 1-2 分钟即可产出样本，比当时最先进方法（需多个 GPU 小时）快一到两个数量级，但样本质量仍有差距。当时官方发布了预训练点云扩散模型及评估代码与模型。

**阅读价值：**了解一种以采样速度换取样本质量的 3D 生成两阶段扩散架构，可用于快速生成 3D 点云或参考其权衡设计。

**证据与限制：**官方报告当时样本质量不及最先进方法；页面对方法细节描述有限，需查阅原文论文与代码仓库了解具体实现。

[原文](https://openai.com/index/point-e)
