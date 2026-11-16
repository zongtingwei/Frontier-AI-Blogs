---
article_id: ac67a5f12ec971da5378
source_content_hash: 4de9192ddddd0493a39dfdfd5dc7b4a4bda88b65b1b81074447f212da7385dc1
generated_at: '2026-11-16T06:29:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4de9192ddddd0493a39d
source_anchor: Of these, 17 met our criteria. We’re releasing all 211 designs and
  their data as a resource
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:29:41+00:00'
  source_content_hash: 4de9192ddddd0493a39dfdfd5dc7b4a4bda88b65b1b81074447f212da7385dc1
  reading_scope: full_text
---

# Claude 设计针对蝎神经毒素的蛋白结合剂

Anthropic 让内部研究模型在 Claude Science 中以一个初始提示和四次跟进提示、约 64 小时内主要自主运行，针对来自四个地区蝎种的五种神经毒素（Cn2、Ts1、AaH I、AaH II、LqhIII）从头设计蛋白 minibinder。Claude 用 12 个设计工具生成 318,484 个设计并筛选出 180 个，团队补充 31 个；Adaptyv Bio 和 Twist Bioscience 用 SPR 实验测试全部 211 个设计，17 个（均针对单一毒素）达到结合剂标准，其中最强的 Cn2-B1 和 Cn2-B2 对 Cn2 的亲和力为个位数纳摩级，竞争实验提示它们结合与可中和 Cn2 的抗体 LR 相同或邻近的表位。全部 211 个设计及数据已在 Hugging Face 公开。

**阅读价值：**展示了 AI 在数天内并行设计多种难靶向毒素结合剂的可行性，公开的 211 个设计及结合数据可供研究者复用和改进；对被忽视的热带病（蝎蜇伤）治疗发现流程有参考价值，也说明了多毒素结合剂设计尚未成功这一边界。

**证据与限制：**结合实验仅针对实验室重组毒素，未在细胞环境（in vitro）或活体动物（in vivo）中测试中和效果，因此官方明确不宣称已制成抗蝎毒血清；17 个结合剂均只针对单一毒素，没有任何多毒素设计通过标准；博客介绍时结合剂尚未验证是否与天然毒液纯化的毒素结合。

[原文](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)
