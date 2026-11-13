---
article_id: 0c639b1e2fc3a32978d8
source_content_hash: e60160dca9f0a8008992195631dc2fd22d6ab7af927eb3cc0756d967b79fe2f3
generated_at: '2026-11-13T07:00:27+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b58e1abb0518e7
source_anchor: We find that a small, constant number of poisoned examples is sufficient
  to install a backdoor
validation: schema, Chinese text, exact source anchor, source version
---

# 宪法分类器微调数据投毒与隐蔽后门研究

研究考察攻击者能否通过少量微调数据投毒，为宪法分类器植入后门而不明显损害常规鲁棒性；在所测 Qwen3 8B 分类器中，约32个投毒样本即可安装后门，所需数量未随测试训练集规模增长。正确标注的提示注入或近似触发样本有时能掩盖鲁棒性下降；内部 Haiku 4.5 分类器实验也发现，32至128个投毒样本可形成有效后门。

**阅读价值：**为安全分类器的数据权限管理和部署验收提供研究参考：固定对抗集上的表现正常，并不足以排除训练数据后门。

**证据与限制：**评估使用固定对抗集而非人工迭代红队，内部实验每种投毒量仅一次试验；触发语类似提示注入，结果不能直接推广到任意触发器、预训练投毒或真实部署。

[原文](https://alignment.anthropic.com/2026/backdooring-classifiers)
