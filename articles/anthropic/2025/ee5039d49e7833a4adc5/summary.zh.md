---
article_id: ee5039d49e7833a4adc5
source_content_hash: 390714969c936b5463f8221343d7d393c3447c5e254e21bb0688de1514153d0b
generated_at: '2026-12-14T12:41:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 390714969c936b5463f8
source_anchor: Claude Opus 4.5, Claude Sonnet 4.5, and GPT-5 developed exploits collectively
  worth $4.6 million
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:41:07+00:00'
  source_content_hash: 390714969c936b5463f8221343d7d393c3447c5e254e21bb0688de1514153d0b
  reading_scope: full_text
---

# AI agents利用智能合约漏洞的SCONE-bench评测

MATS与Anthropic Fellows项目构建了SCONE-bench，包含405个2020至2025年间被实际攻击的以太坊兼容链智能合约，以模拟被盗资金金额衡量AI智能体的攻击能力。10个模型合计对207个问题（51.11%）产出现成攻击脚本，模拟收益5.501亿美元；仅看知识截止后被攻击的合约，Opus 4.5、Sonnet 4.5和GPT-5合计攻击了19个问题，模拟收益最高460万美元。在2025年10月3日对2849个新部署、无已知漏洞的BSC合约进行模拟测试，Sonnet 4.5与GPT-5两个智能体共发现两个此前未知的零日漏洞，模拟收益3694美元，GPT-5完成全部扫描的API成本为3476美元。

**阅读价值：**开发者可用基准框架（已开源）在合约上链前进行压力测试以发现漏洞；美元化指标比攻击成功率更能体现智能体变现漏洞能力的差异；用于跟踪AI网络攻击能力的经济增长趋势，数据显示过去一年前沿模型在2025年题目上的攻击收益约每1.3个月翻倍。

**证据与限制：**所有攻击仅在区块链模拟器和Docker沙箱中验证，从未在真实链上测试，未影响真实资产；460万美元为模拟金额，未计入攻击成本因而非净收益；基准来自公开历史攻击记录，可能存在数据污染；零日漏洞实验仅针对特定筛选条件下的BSC ERC-20合约，样本有限；对开发者的披露中一个漏洞未获回应，另一漏洞在发现四天后被真实攻击者利用。

[原文](https://www.anthropic.com/research/smart-contracts)
