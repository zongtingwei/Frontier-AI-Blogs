---
article_id: 7b05633a7b37d8159883
source_content_hash: 4ce92068677ecfd553acafba6f320e0697b40c29ec074e170b7ed3acd089e004
generated_at: '2026-11-13T15:00:56+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 4ce92068677ecfd553ac
source_anchor: We find that stronger models lead to more efficient outcomes, though
  not monotonically.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:00:56+00:00'
  source_content_hash: 4ce92068677ecfd553acafba6f320e0697b40c29ec074e170b7ed3acd089e004
---

# Project Swap报告：AI代理图书交易实验

报告构建了由201名Anthropic员工及其Claude代理参与的六地图书易货市场：Fable 5根据简短半结构化访谈生成全池排序，代理在去中心化交易厅提议双边或多方交换，现场使用Opus 4.8并随机分配“ruthless”或“prosocial”指令，同时以最优分配和Top Trading Cycles作基准，并重跑80个统一模型、60个混合模型交易场。基于188份参与者自排序，访谈排序的书对一致率为61%（随机50%，流行度53%，协同过滤55%）；按本人排序，市场效率为0.55，理论最优为0.89，其中85%的差距归因于偏好表示不准，15%归因于自由交易。按Claude排序，Haiku与Opus交易场均值分别为0.75和0.88（最优0.95），更强模型通常带来更高效率但并非单调，且模型差异大于“ruthless”相对“prosocial”约0.02的优势；后续作答者满意度均值为7.2/10，并自报愿交出约30%的年度购书预算。

**阅读价值：**为代理进入市场前的偏好表示抽样测试、模型与谈判指令选择提供可复用实验框架；其结果也提示市场设计需分别处理代理身份与准入、交易履约、过程回放、隐私、消息限速及拥塞，而非只优化最终分配。

**证据与限制：**实验是员工内部、低风险的图书交换，参与者不具人口代表性且更可能信任Claude；排序任务没有努力奖励，所谓真实偏好可能有噪声，最终调查仅59%员工作答，满意度和预算委托比例存在自报与选择偏差。所有代理均为经过合作取向训练的Claude，未测试对抗性代理，交易时长、并发、登记和规则提示也保持固定，因此不能据此推断真实或高风险市场的效率、公平性与信任水平。

[原文](https://assets.claude.com/3818cf6119b88f9714d995f6549fa8aac0bd5ab5.pdf)
