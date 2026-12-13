---
article_id: 49b5a8702a50f62ba5fd
source_content_hash: 7d45abf66e114aeaca2b1280ebaf52ed872b56eea12a5d5252a7f85516f6a16a
generated_at: '2026-12-13T12:33:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7d45abf66e114aeaca2b
source_anchor: the first 3D structure of a vault particle found in prokaryotic cells
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:28+00:00'
  source_content_hash: 7d45abf66e114aeaca2b1280ebaf52ed872b56eea12a5d5252a7f85516f6a16a
  reading_scope: full_text
---

# Anthropic 生物学实验室用 Claude 解析原核生物 vault 颗粒首个三维结构

博客介绍 Anthropic 生物学实验室在 Claude 协助下首次解析了原核细胞中的 vault 颗粒三维结构。团队用 Claude 在约150亿个预测蛋白中搜索 vault 蛋白同源物，用无细胞系统和 E. coli 表达候选蛋白，改用尺寸排阻色谱（替代传统蔗糖密度梯度离心）将纯化时间从约3天缩短到约90分钟，并通过冷冻电镜确定噬菌体来源的 L05 vault 结构：由96个单一蛋白拷贝组成，质量约9.5兆道尔顿，尺寸约54×45纳米，内部体积比哺乳动物 vault 大约25%。团队还通过蛋白片段重复将 vault 体积再扩大约20%，并验证帽部区域对封闭壳体必要。vault 的功能仍未确定。

**阅读价值：**提供了 vault 在细菌和噬菌体中可组装成完整颗粒的首个结构与实验方法，可用作研究 vault 进化和组装机制的简化体系；文中分离流程和 Claude 辅助 cryo-EM 处理（首个模型34小时完成）展示了 AI 辅助结构生物学的具体工作流，另提到结构内一个疑似辅酶A的小分子可作为功能线索。

**证据与限制：**vault 的生物功能尚未确定，疑似辅酶A的小分子未获确证；vault 仅在 E. coli 中表达验证，未在其天然宿主细菌和噬菌体中测试；结果以 bioRxiv 预印本形式发布，尚未说明经过同行评审；cryo-EM 分析阶段使用了数百块 GPU，超出一般学术机构的算力条件；实验过程中的效率提升（如90分钟纯化、34小时建模）为博客自报数据，属参考价值。

[原文](https://www.anthropic.com/research/investigating-vault-particles-with-claude)
