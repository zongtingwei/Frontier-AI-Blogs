---
article_id: 4c483166339e6de16274
source_content_hash: d0f9fbc48dd0a1aa92c03d2a5595c8364553e95902e9c8d82b05520bd23977bf
generated_at: '2026-11-16T11:26:44+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d0f9fbc48dd0a1aa92c0
source_anchor: The model predicted a strong increase in antigen presentation when
  silmitasertib was applied
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:26:43+00:00'
  source_content_hash: d0f9fbc48dd0a1aa92c03d2a5595c8364553e95902e9c8d82b05520bd23977bf
  reading_scope: full_text
---

# 基于 Gemma 的 C2S-Scale 提出并在细胞实验中验证抗原呈递增强假设

博客介绍与耶鲁合作开发的270亿参数 C2S-Scale：基于 Gemma，在具有低水平干扰素信号的患者样本和无免疫背景的细胞系两种情境下，虚拟筛选超过4000种药物。模型预测 CK2 抑制剂 silmitasertib 可条件性增强抗原呈递；在训练未见的人神经内分泌细胞模型中，官方报告其与低剂量干扰素联用使抗原呈递约增加50%，药物单用无效，干扰素单用仅有温和作用。

**阅读价值：**为设计双情境虚拟筛选、寻找依赖免疫背景的药物协同效应提供研究参考；文中附预印本、模型资源和代码入口，可用于审查方法与后续复现。

**证据与限制：**结果属于计算预测后的体外细胞验证，虽报告多次重复，但不构成动物或临床疗效证据。文中未明确约50%增幅的比较基准，作用机制及进一步临床前、临床验证仍待研究。

[原文](https://blog.google/innovation-and-ai/products/google-gemma-ai-cancer-therapy-discovery)
