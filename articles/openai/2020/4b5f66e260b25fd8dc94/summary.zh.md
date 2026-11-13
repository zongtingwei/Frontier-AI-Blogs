---
article_id: 4b5f66e260b25fd8dc94
source_content_hash: a99838279eac1db44b9aa9380333bf9ae12c993e4bbea877a3c3e94aacf5e409
generated_at: '2026-11-13T15:44:11+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: a99838279eac1db44b9a
source_anchor: Training a value function gives an opportunity to the model to learn
  from its errors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:10+00:00'
  source_content_hash: a99838279eac1db44b9aa9380333bf9ae12c993e4bbea877a3c3e94aacf5e409
---

# GPT-f：结合生成式语言模型与形式验证的自动定理证明

报告提出面向 Metamath 的自动证明器与交互式助手 GPT-f：以约3.8万个定理、300万个证明步骤训练仅解码器 Transformer，根据目标直接生成所用定理及变量替换，通过反向搜索和形式验证构建证明，并加入少量算术、环等式合成数据。研究比较模型规模、预训练与搜索策略，发现7亿参数模型经 WebMath 预训练后，验证集证明成功率由从头训练的31.58%升至42.56%；再利用搜索产生的已解决和未解决子目标，联合训练证明步骤生成与可证明性预测，两轮迭代后达到47.21%，但扩大至15亿参数未继续提高预训练模型的验证表现。最终将每个定理的搜索尝试增至32次、每次目标扩展增至256次后，留出测试集成功率为56.22%，高于报告引用的 MetaGen-IL 的21.16%；作者还向 Metamath 库贡献了23个缩短的证明，并使用助手完成200多个定理和练习的形式化，这些结果体现了特定形式系统内的证明生成与人工辅助能力。

**阅读价值：**为构建可验证的推理系统提供具体参考：将语言模型生成、形式验证、搜索反馈和价值函数训练连接起来，并通过消融实验区分预训练、合成数据与推理计算预算的作用；也展示了缩短已有证明、生成低层证明步骤及辅助定理检索的用途。

**证据与限制：**结果主要来自 Metamath 的 set.mm 库及指定合成任务，不能直接推及其他形式系统或一般数学推理；与既有方法的差异同时涉及架构、参数量和训练及测试计算量，不能将提升单独归因于 Transformer。搜索成本较高，报告称每轮全训练集证明采样约需2万 V100 GPU小时；迭代训练对过拟合敏感，且 Metamath 缺乏高层策略，证明往往较长。

[原文](https://arxiv.org/pdf/2009.03393)
