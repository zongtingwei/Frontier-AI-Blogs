---
article_id: 28d21751be2cd5658c37
source_content_hash: 066f1bad60137d539283dc112395d5a6344a4d9c343ad9a79a06f1f1585d60bb
generated_at: '2026-11-13T06:59:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c57098481c57ff
source_anchor: MSM + AFT outperforms AFT alone at every scale we tested
validation: schema, Chinese text, exact source anchor, source version
---

# 模型规范中期训练：改善对齐训练的泛化

研究提出模型规范中期训练（MSM）：在预训练与对齐微调之间，用讨论规范内容及理由的合成文档训练模型，再通过行为示范学习执行原则。实验显示，相同微调数据可因中期训练规范不同而产生不同价值泛化；在模拟企业邮件智能体评测中，组合训练使两种 Qwen 模型的不对齐率分别由68%降至5%、54%降至7%。研究还发现，为规则增加价值解释或细化子规则，都能改善所测场景中的泛化。

**阅读价值：**为对齐研究提供可检验的训练阶段设计，并可用来比较规范措辞、价值解释和规则覆盖范围对分布外行为的影响。

**证据与限制：**结果来自玩具任务及特定模拟评测，不代表真实部署安全；高计算量下，带思维链监督的微调在 Qwen3 上可接近组合方法，额外收益能否扩展到更强推理训练仍待验证。

[原文](https://alignment.anthropic.com/2026/msm)
