---
article_id: c9e869448429e5997616
source_content_hash: 5f932a0d600807cfad470b3fb585fe9a21e34d4eb95ec0062898e221119fdeea
generated_at: '2026-11-13T15:09:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5f932a0d600807cfad47
source_anchor: increasing the unknown entity latent induces almost 100% refusal across
  all entity types
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:14+00:00'
  source_content_hash: 5f932a0d600807cfad470b3fb585fe9a21e34d4eb95ec0062898e221119fdeea
---

# SAE 研究报告：语言模型中的实体识别方向与知识感知幻觉机制

该 ICLR 2025 报告用稀疏自编码器（Gemma Scope 的 JumpReLU SAE）在 Gemma 2 2B/9B 和 Llama 3.1 8B（LlamaScope）的残差流中发现“实体识别”latent：在实体末 token 上，部分 latent 几乎只在模型能回忆属性的已知实体（球员、电影、城市、歌曲，来自 Wikidata）或未知实体上激活，且跨实体类型泛化，最佳 latent 集中在中间层。这些方向具有因果作用：尽管 SAE 在 base 模型上训练，对未知实体问题向上调节未知实体 latent 使 chat 模型在全部四类实体上拒答率接近 100%，而向上调节已知实体 latent 可使模型对未知实体编造答案（幻觉）；对该方向做权重正交化则大幅降低拒答率，说明 chat 微调复用了 base 模型已有的机制。机制分析显示这些方向通过调节下游属性抽取头（如 Gemma 2 2B 的 L18H5、L20H3）对实体 token 的注意力来影响事实回忆回路，也影响模型对“你是否确定知道该实体”问题表达不确定性的 logit。报告还找到与不确定性相关的 latent，用激活值区分正确与错误回答，在 Gemma 2B IT 第 13 层 SAE 上达到 73.2 AUROC、校准阈值后 F1 约 72。报告用 FineWeb 语料上的 next-token 概率分析排除了“latent 只编码 token 似然”的替代解释，并在 283 个知识截止（2024 年 8 月）后发布的歌曲上验证激活模式（如 Gemma 2 2B：已知 latent 6%、未知 latent 53%）。

**阅读价值：**为幻觉机制研究提供了可复用的方法：基于已知/未知实体分离分数和 t 统计量筛选 SAE latent，用 steering、权重正交化和 activation patching 做因果验证；可借此理解模型知识拒答的内部回路，或探索基于内部表征的错误回答检测思路。代码开源于 github.com/javiferran/sae_entities。

**证据与限制：**实体“已知/未知”标签基于模糊字符串匹配的属性回答，可能存在标注误差；作者承认已知实体的激活模式与“自知识”是间接推断，且知识感知的存在不必然意味着其他形式的自我认知。不确定性 latent 区分正确/错误回答的 AUROC 73.2 仅为初始探索结果，非部署级检测器；Steering 系数 α 需按模型和层调选。结论限于所测 Gemma 2 与 Llama 3.1 8B 上的事实回忆类查询，向其他模型或任务的泛化未经充分验证，方法仅具参考价值。

[原文](https://arxiv.org/pdf/2411.14257)
