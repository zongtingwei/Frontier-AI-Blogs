---
article_id: 21425385112b9ed6a50d
source_content_hash: eb3c7dae6c10f97689a9f814d7921579cab0871df8eb7f2d399b1ef6ad45ae2d
generated_at: '2026-11-13T07:03:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ff59009b57d5b3
source_anchor: we can test this by artificially suppressing or amplifying the feature
  while the model runs
validation: schema, Chinese text, exact source anchor, source version
---

# AI 的差异比较工具：发现新模型的行为变化

文章介绍跨架构模型比较方法 Dedicated Feature Crosscoder，通过共享特征与各模型专属特征字典，筛查不同模型之间的潜在行为差异。研究在所比较的开放权重模型中识别出涉及政治立场和版权拒绝的特征，并通过增强或抑制特征，验证部分输出行为随之变化。作者将其定位为高召回筛查工具，用于从大量候选特征中确定值得进一步审计的方向。

**阅读价值：**为模型升级审计提供基准测试之外的参考路径：先定位内部表征差异，再用干预实验检验其与具体行为的联系。

**证据与限制：**研究尚未应用于前沿模型，专属特征仅相对于所比较模型成立；方法不能判定行为来自刻意训练还是数据影响。大量候选特征不对应实质风险，部分抑制实验也未见明显效果。

[原文](https://www.anthropic.com/research/diff-tool)
