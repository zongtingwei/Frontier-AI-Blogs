---
article_id: ac67a5f12ec971da5378
source_content_hash: aba3bf27c1954c0a80648d45b065f1525818f1fb608172b25cff758ad244a09e
generated_at: '2026-12-14T12:40:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aba3bf27c1954c0a8064
source_anchor: Of these, 17 met our criteria. We’re releasing all 211 designs and
  their data as a resource for the field.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:01+00:00'
  source_content_hash: aba3bf27c1954c0a80648d45b065f1525818f1fb608172b25cff758ad244a09e
  reading_scope: full_text
---

# Claude 设计针对蝎神经毒素的蛋白结合剂

Anthropic 让内部研究模型在 Claude Science 中主要自主运行64小时，使用12种设计工具生成318,484个蛋白设计并筛选出180个，团队补充31个后共211个，针对四种蝎子的五种神经毒素（Cn2、Ts1、AaH I、AaH II、LqhIII）设计 minibinder。合作方 Adaptyv Bio 与 Twist Bioscience 用表面等离子共振（SPR）实验测试，17个设计达到结合剂标准，全部针对单一毒素；最强的 Cn2-B1 和 Cn2-B2 对 Cn2 的亲和力达个位数纳摩尔级别，竞争实验提示其结合位点与已知可中和 Cn2 的抗体 LR 相同或相近。

**阅读价值：**说明 AI 可在数天内为多个难靶向毒素并行设计出经实验验证的结合剂；全部211个设计及实验数据已在 Hugging Face 公开，可供抗蛇毒/抗蝎毒研究复用；文中还给出从结合到成药（毒液来源毒素验证、膜片钳功能测试、小鼠实验）的下一步路径。

**证据与限制：**结合实验仅针对实验室表达的重组毒素，未在细胞环境或活体动物中验证中和效果，故不构成抗毒素药物；多毒素结合剂设计均未达标；实验成功率（单毒素设计18%）与既往蛋白设计活动水平相当；外部专家意见为参考性评价，非疗效结论。

[原文](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)
