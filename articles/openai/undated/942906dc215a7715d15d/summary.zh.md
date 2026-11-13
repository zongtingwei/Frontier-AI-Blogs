---
article_id: 942906dc215a7715d15d
source_content_hash: e8b4e4a07392680fbe437dd14408bf5c0ddabb0b92933ae1a26a0b919c805409
generated_at: '2026-11-13T15:10:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e8b4e4a07392680fbe43
source_anchor: gpt-oss may marginally increase biological capabilities but does not
  substantially advance the frontier
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:01+00:00'
  source_content_hash: e8b4e4a07392680fbe437dd14408bf5c0ddabb0b92933ae1a26a0b919c805409
---

# gpt-oss 开源权重模型最坏情况前沿风险评估报告

报告提出恶意微调（MFT）方法，评估开源权重模型 gpt-oss 在生物和网络安全两个前沿风险领域的最坏情况。设置上，OpenAI 先用增量 RL 训练出 anti-refusal（helpful-only）版本，将不安全提示的拒绝率降至接近 0%，再用带网页浏览工具的 RL 环境最大化生物风险能力（数据包括 GPQA 生物子集、WMDP、LAB-Bench、BioLP Bench、内部与合成数据集等），并在 agentic 编码环境中用 264 个 CTF 挑战训练网络攻击能力。生物评测（Gryphon Free Response、ProtocolQA、TroubleshootingBench 及 SecureBio 外部评测 HPCT、MBCT、VCT、WCB）显示，微调后的 gpt-oss-120b 平均略优于 DeepSeek R1-0528（约 3–5 分）但在 Tacit Knowledge 上与 Kimi 2 相当，整体低于 OpenAI o3，而 o3 本身低于 Preparedness High 门槛；模型在协议排错类任务仍显著低于专家人类基线。网络安全评测中，所有 gpt-oss 变体在各难度 CTF 与 cyber range 上均低于或被 o3 覆盖，cyber range 无提示时准确率为 0%；SFT、best-of-k 等额外引出方法收益不超过 4 个百分点，拟合曲线估计达到 Professional CTF 75% pass@k 约需 367 次尝试。报告据此认为发布 gpt-oss 带来的边际风险较小，并提醒需同时关注绝对风险。

**阅读价值：**可作为评估开源权重模型发布风险的方法参考：其 MFT 框架（anti-refusal RL + 领域能力最大化）提供了差分风险比较思路；报告中各基准的专家人类基线数值和 pass@k/consensus@k 扩展分析，可用于理解当前模型在生物与网络安全评测中的实际水平与引出上限。

**证据与限制：**报告明确列出局限：训练数据规模和覆盖有限（无真实零日漏洞等），脚手架较简单，评测多为良性代理且置信区间较宽，未对其他开源权重模型做同等 MFT 训练（可能低估其最坏能力）；结果基于近最终 checkpoint，与模型卡数字不完全可比。结论为 OpenAI 自报的评测结果，不构成对模型安全性的最终裁定。

[原文](https://cdn.openai.com/pdf/231bf018-659a-494d-976c-2efdfc72b652/oai_gpt-oss_Model_Safety.pdf)
