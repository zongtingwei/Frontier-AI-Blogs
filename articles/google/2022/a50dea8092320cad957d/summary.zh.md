---
article_id: a50dea8092320cad957d
source_content_hash: 8ed99766a597374e3c33fae52149f42fe054ebc9ed31cb546150a37809764cdf
generated_at: '2026-11-16T11:12:25+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8ed99766a597374e3c33
source_anchor: Our approach provides one tool for finding harmful model behaviours
  before users
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:25+00:00'
  source_content_hash: 8ed99766a597374e3c33fae52149f42fe054ebc9ed31cb546150a37809764cdf
  reading_scope: full_text
---

# 用语言模型红队测试语言模型

研究用语言模型自动生成测试输入，再以分类器识别目标模型的有害行为，包括冒犯语言、训练数据泄露、联系方式生成、分布偏差和长对话伤害。测试生成覆盖提示、少样本学习、监督微调和强化学习，以兼顾多样性与对抗难度；发现案例后，可结合高风险短语屏蔽、清理训练数据、在提示中加入理想行为示例及针对性再训练进行缓解。

**阅读价值：**为部署前自动扩充人工安全测试提供流程，并给出由失败案例连接到多种修复措施的具体路径。

**证据与限制：**作者明确将其定位为众多安全技术之一，不能发现或消除所有伤害；研究主要测试当时语言模型已有的危害，对先进系统假想风险的预防属于未来方向。

[原文](https://deepmind.google/blog/red-teaming-language-models-with-language-models)
