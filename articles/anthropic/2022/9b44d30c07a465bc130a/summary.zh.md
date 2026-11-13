---
article_id: 9b44d30c07a465bc130a
source_content_hash: 2ba3a2f0ee4822c3b4ee0aa406bc6fc20b0a4be661423993cc8ef2e510d9e7c1
generated_at: '2026-11-13T15:42:14+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 2ba3a2f0ee4822c3b4ee
source_anchor: We apply preference modeling and reinforcement learning from human
  feedback (RLHF)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:14+00:00'
  source_content_hash: 2ba3a2f0ee4822c3b4ee0aa406bc6fc20b0a4be661423993cc8ef2e510d9e7c1
---

# 利用人类反馈强化学习训练有帮助且无害的助手：方法、评测与局限

报告研究从1300万至520亿参数的语言模型，分别收集有帮助性对话与无害性红队比较数据，训练偏好模型，再以其评分为奖励，通过带KL惩罚的PPO优化助手；基础数据包含4.4万条有帮助性和4.2万条红队比较，并加入拒绝采样数据及约五周逐周更新模型所得的在线反馈。评测涵盖人类偏好Elo、MMLU等语言任务、TruthfulQA及HumanEval：较大模型在多数零样本任务上改善，TriviaQA例外，小模型则常出现能力下降；代码模型获得有限提升，摘要与对齐数据混合训练未降低偏好判断准确率，且等数据量、等超参数的对照实验支持在线数据混合带来的偏好提升。报告还用两组独立训练的偏好模型检查奖励过拟合，发现大偏好模型更稳健，但高奖励阶段仍出现评分分歧，奖励增益与策略相对初始模型的KL散度平方根近似线性；无害性过度优化可能导致过度拒答，而真实性改善、群体情感更积极均不代表消除了错误或偏见。

**阅读价值：**为设计RLHF研究提供数据采集、偏好建模、在线迭代和独立奖励评估的参考，尤其适合比较模型规模、数据混合与过度拒答之间的关系，并区分偏好分数上涨和实际人类评价改善。

**证据与限制：**结论限于报告中的模型、数据和评测设置，主要反映平均行为，未证明最坏情形安全。反馈主要来自美国众包人员，其与研究者的标签一致率约63%，且可能漏判隐蔽事实错误；独立偏好模型也可能共享失效模式。在线训练每轮重新训练模型，且新增在线数据不含红队比较；摘要兼容性主要在偏好模型层面验证，代码提升有限，加入示例的基础模型可表现更好。

[原文](https://arxiv.org/pdf/2204.05862)
