---
article_id: 28adad6ac48b8ef49f43
source_content_hash: e752abbeee6bf9586a68f1c6689a28b8498da5edcb82b503b3b7b9dd828920ab
generated_at: '2026-11-13T08:34:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3774c0acd52b1f
source_anchor: produces 3D models in only 1-2 minutes on a single GPU.
validation: schema, Chinese text, exact source anchor, source version
---

# Point‑E：从复杂提示生成三维点云的系统

研究介绍 Point‑E 的两阶段生成方法：先用文本到图像扩散模型生成单张合成视图，再由以该图像为条件的第二个扩散模型生成三维点云。官方报告其在单张 GPU 上约需一至两分钟，采样速度比当时最先进方法快一至两个数量级，但样本质量仍有差距；文章同时宣布发布预训练点云模型及评估代码和模型。

**阅读价值：**为关注生成速度与计算成本的三维原型探索提供技术参考，并提供可用于复现和评估的模型资源。

**证据与限制：**原文明确承认样本质量落后于当时最先进方法；页面未给出具体硬件型号、评测细节或不同提示下的成功率。

[原文](https://openai.com/index/point-e)
