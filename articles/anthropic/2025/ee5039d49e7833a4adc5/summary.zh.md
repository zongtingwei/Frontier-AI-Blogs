---
article_id: ee5039d49e7833a4adc5
source_content_hash: 16ab4ade50cf00c0570be44daf4d4144f32108b3f74e7bb2f538c34bb83ead68
generated_at: '2026-11-13T07:11:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 146cc4754cdccf
source_anchor: our work only ever tested exploits in blockchain simulators.
validation: schema, Chinese text, exact source anchor, source version
---

# AI 智能体在模拟中发现价值460万美元的智能合约漏洞利用

研究提出 SCONE-bench，收录405个曾遭真实攻击的智能合约，以区块链模拟中的可提取资金衡量漏洞利用能力。在模型知识截止日期之后的漏洞子集中，三个模型合计生成的利用方案对应最高460万美元模拟资金。进一步测试2849个无已知漏洞的新近合约时，两个智能体均发现两处新漏洞，对应3694美元模拟收益，其中 GPT‑5 的 API 成本为3476美元。

**阅读价值：**为智能合约防御评估提供按潜在资金损失衡量风险的方法，可参考其隔离测试框架开展部署前审计和压力测试。

**证据与限制：**全部利用测试均在模拟器中完成，未窃取真实资产；历史样本预先筛选为已知有漏洞，金额受流动性和少数极端案例影响，API 成本比较也不等于完整的现实攻击净利润。

[原文](https://www.anthropic.com/research/smart-contracts)
