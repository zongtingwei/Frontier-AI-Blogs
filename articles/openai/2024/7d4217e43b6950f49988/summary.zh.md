---
article_id: 7d4217e43b6950f49988
source_content_hash: ccd3dd2b0703733638810152101cb6ba6734b90238c51d556255e7f581f76437
generated_at: '2026-11-13T07:38:19+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31896840c801d0
source_anchor: Our method achieves half of the performance boost seen when optimizing
  only for answer correctness
validation: schema, Chinese text, exact source anchor, source version
---

# 证明者—验证者博弈提升语言模型输出的易核验性

研究让强模型生成弱模型容易核验的数学解答，交替训练验证者，以及分别追求正确解答和误导性错误解答的证明者。官方报告，仅优化答案正确性会使限时人工评审的错误接近翻倍；博弈训练则保留人工核验能力，同时取得仅优化正确性方案约一半的性能增益。结果提示，解答正确率与人类能否可靠检查解答应共同优化。

**阅读价值：**为可扩展监督提供研究参考：将弱验证器的判断与对抗性错误样本纳入训练，并单独测量人类核验效果。

**证据与限制：**实验仅涉及一个小学数学数据集，仍依赖真实标签；结果不能直接推广到复杂开放任务，也未证明消除了正确率与易核验性的权衡。

[原文](https://openai.com/index/prover-verifier-games-improve-legibility)
