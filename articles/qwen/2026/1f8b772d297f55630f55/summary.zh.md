---
article_id: 1f8b772d297f55630f55
source_content_hash: a21ec1aa11d4e52e11401ae02c0ee83633dbdfd260801a08274b2d1c23a1333a
generated_at: '2026-12-16T16:48:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a21ec1aa11d4e52e1140
source_anchor: We introduce E-Commerce Bench, the first open-source benchmark
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:48:15+00:00'
  source_content_hash: a21ec1aa11d4e52e11401ae02c0ee83633dbdfd260801a08274b2d1c23a1333a
  reading_scope: full_text
---

# E-Commerce Bench：用一年期电商经营评测 LLM 智能体的长程能力

报告介绍 E-Commerce Bench，据报告介绍是首个开源基准，将确定性供应商谈判、动态事件与多店经营整合进 365 天的持续商业运营。环境数据源自真实电商平台：6,886 个商品、60 个类目、576 个供应商（152 个欺诈），需求由固定的多因子模型（价格弹性、周末、季节性、促销、事件、信誉）驱动，供应商定价与接受/拒绝决策由确定性谈判内核给出，LLM 仅负责把决策渲染为对话，以保证可复现。智能体从 10 万元本金出发，可最多同时开 4 家店，需做市场调研、议价、进货、定价、发货、退货与现金流管理，避免银行账户连续 10 天为负导致破产。评测 18 个前沿及开源模型各 5 集，按年末总资产及议价质量、防欺诈、偿付能力、运营效率、执行、长期学习六个维度打分。结果：GPT-5.6 Sol 资产最高（约 14.3 倍，¥1,431,425）但防欺诈排 16/18；Claude Opus 4.7 议价（CSE+ 0.811）与防欺诈最优；开源中 Qwen3.8-Max-Preview 领先（¥416,252，约 4.2 倍）。18 个模型无一在全部七个维度占优；90 集中 10 集破产。重复订购中 Qwen3.8-Max-Preview（AnchorRatio 0.834）与 Gemini 3.5 Flash（0.918）是仅有的两个低于随机基线、表现出压价迹象的模型，其余 16 个模型在 8,647 次重复订购中缺乏利用历史价格改进议价的证据。

**阅读价值：**可用于复现或比较 LLM 智能体在长程、多维度商业任务上的表现；其确定性经济与谈判内核设计可借鉴用于构建可复现的多方交互评测；按维度拆解的评测方法（议价、防欺诈、偿付、效率、执行、学习）可推广到其他持续型智能体基准；附录中的失败模式检测规则可用于诊断智能体经营策略缺陷。

**证据与限制：**结果基于模拟环境与每模型仅 5 集，样本量小（报告自述五集是小样本）；欺诈判定受渲染 LLM 采样噪声影响；防欺诈与议价指标不受订单量加权，衡量单笔议价技能而非现金节省；学习指标假设各周期难度可比且未按订单规模加权；评测结果反映模拟商业环境，不代表真实电商经营或临床场景；两处数据层异常（供应商邮箱后缀泄漏欺诈标签、部分退货文案低估数值区间）可能被利用或影响解读。

[原文](https://arxiv.org/pdf/2608.30730)
