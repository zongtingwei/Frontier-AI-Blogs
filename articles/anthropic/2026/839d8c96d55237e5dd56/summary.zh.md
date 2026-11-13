---
article_id: 839d8c96d55237e5dd56
source_content_hash: 4c20f7e67dab828865b1a985facd67080290a016dfbf52fc8856da1b19c1032b
generated_at: '2026-11-13T15:25:53+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 4c20f7e67dab828865b1
source_anchor: These results show that GRAM enables robust capability removal via
  architectural separation during training.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:25:53+00:00'
  source_content_hash: 4c20f7e67dab828865b1a985facd67080290a016dfbf52fc8856da1b19c1032b
---

# GRAM：通过模块化预训练实现模型能力访问控制

报告提出梯度路由辅助模块（GRAM），在Transformer的MLP层加入领域专属小模块，按数据标签控制前向激活与梯度更新，并为不同参数组配置独立优化器，使推理时移除模块即可限制相应能力，同时保留通用能力。研究使用合成故事及病毒学、网络安全、核物理和Lisp代码数据，在8亿参数实验中采用160亿核心与1.6亿辅助训练词元，将验证交叉熵换算为相对基线的等效计算量比，并通过有限数据微调检验能力恢复；GRAM整体接近分别过滤数据训练的模型，在五种能力配置下训练计算量为后者的五分之一，且比MaxEnt事后遗忘更能抵抗能力恢复。报告还发现，多模块组合时GRAM的保留能力较稳定，在仅半数数据有标签、调整模块尺寸的4亿参数实验中，其遗忘集计算量比为0.60，低于过滤与FT-LoRA的0.85；5000万至50亿参数实验显示隔离效果总体随规模增强，但这些结果主要衡量语言建模损失，尚不能证明实际部署中的风险已被消除。

**阅读价值：**为需要按授权提供不同领域能力的模型设计提供预训练方案，并给出与数据过滤、分支微调及事后遗忘的计算成本和能力保留比较。模块组合、部分标签训练及微调恢复评测可作为研究访问控制机制的实验参考。

**证据与限制：**评估主要依赖交叉熵及其拟合得到的计算量比，能力恢复测试使用固定有限数据预算，不能排除更强攻击下的恢复；高度重叠能力可能无法清晰分离，前沿规模、生产部署及指令微调或RLHF后的效果尚未验证。20亿和50亿参数档各仅一次运行；50亿档的异常保留增益涉及改用异质梯度累积，同时沿用此前为补偿均匀累积而提高的辅助数据采样因子、未相应调低，不能简单归因于模型规模。部分标签优势的机制仍属假设。

[原文](https://arxiv.org/pdf/2607.08077)
