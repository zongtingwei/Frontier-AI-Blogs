---
article_id: 680828bc636b9025ab98
source_content_hash: 41528284a7ec61d73dee7ca6c9f86477f4885c80d4647e4f7f383b5971808bea
generated_at: '2026-11-13T14:58:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 41528284a7ec61d73dee
source_anchor: GPT-5.4 can provide estimates that closely match national occupation
  benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:58:01+00:00'
  source_content_hash: 41528284a7ec61d73dee7ca6c9f86477f4885c80d4647e4f7f383b5971808bea
---

# ChatGPT与工资信息查询：WorkerBench 技术报告

报告分析美国消费级 ChatGPT 中工资、薪酬与收入相关消息：2026年1月至2月平均每天近300万条此类消息，其中薪酬计算占26.3%、具体职位占18.5%、创业收入占18.4%。职业类工资搜索集中于创意与体育、管理、医疗、运输等薪酬更不透明或培训投入更大的领域，相对就业占比，创意艺术类、管理、医疗技术类职业最超配；创业类收入查询集中在创作者经济、专业服务咨询和个人服务业。性别差异在整体消息分布中较小（约±1.2至3.2个百分点），但在创业类查询中更明显（如个人服务+9.2个百分点、技能行业-6.8个百分点）。搜索占比与职业内工资离散度（r=0.69）和中位数工资（r=0.44）正相关。报告同时介绍 WorkerBench 评测：以2024年 BLS OEWS 全国职业年均工资为基准测试 GPT-5.4，模型平均绝对误差101美元，平均绝对百分比误差0.1%，99.8%的数值估计落在基准10%以内，平均偏差仅37美元。

**阅读价值：**了解工资信息搜索的实际分布和性别差异，可用于劳动经济学中的信息摩擦研究；WorkerBench 的方法与指标可作为评估模型回答职业工资准确性的参考框架；对用户而言提示全国职业级工资查询可获得接近官方基准的答案。

**证据与限制：**使用数据经去标识化与聚合，研究人员未直接查看用户消息内容，性别通过姓名数据集推断，属于估计而非自报身份。模型准确性仅针对2024年全国 OEWS 职业年均工资，不覆盖地区劳动力市场、公司特定薪酬、奖金、加班、股权、福利或经验差异；搜索与工资离散度的相关关系为描述性观察，不构成因果结论。

[原文](https://cdn.openai.com/pdf/ChatGPT-and-the-price-of-work_report.pdf)
