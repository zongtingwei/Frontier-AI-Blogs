---
article_id: c28c3560fea0bce3798f
source_content_hash: 3feee560f3f5f2021198c2656e0c8798e328d939df0c58632e3792ed03af7916
generated_at: '2026-11-13T15:08:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3feee560f3f5f2021198
source_anchor: Clio reconstructed the ground-truth distribution of topics in a synthetic
  dataset with 94% accuracy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:26+00:00'
  source_content_hash: 3feee560f3f5f2021198c2656e0c8798e328d939df0c58632e3792ed03af7916
---

# Clio：隐私保护的真实世界 AI 使用分析平台技术报告

报告介绍 Anthropic 开发的 Clio（Claude insights and observations），一个用 AI 助手自身来分析数百万对话、并在无需人工阅读原始对话的情况下产出聚合使用洞察的平台。其流水线为：用模型提取每段对话的 facet（如话题、语言、轮数），用 all-mpnet-base-v2 嵌入加 k-means 做语义聚类，用 Claude 3.5 Sonnet 生成集群名称与描述，并递归组织成多层级结构，最后提供地图与树状交互界面。隐私设计采用四层防护：对话摘要时剔除隐私信息、集群聚合阈值（要求足够多的独立账户与对话数）、集群摘要再次剔除隐私、以及模型审计移除含隐私的集群。在 19,476 条多语言合成对话上，Clio 以 94% 准确率重建了已知话题分布（随机基线为 5%），且在所有测试语言上准确率均高于 92%；对 5,000 条对话的隐私审计显示，集群摘要阶段已无低于评分 3 的隐私信息，隐私审计器在人工测试集上准确率 98%。基于 100 万条 Claude.ai Free 和 Pro 对话（不含 Team、Enterprise 及 API 客户）的分析发现，Web 与移动应用开发占对话量逾 10%，写作、研究与教育各占 6-10%，且跨语言用法存在差异（如日语和中文对话中涉及养老与老龄化比例更高）。在安全方面，报告展示了三个案例：识别跨账户的协同滥用（如自动化账号生成 SEO 垃圾内容并被封禁）、在 Claude 3.5 Sonnet 计算机使用功能发布与 2024 年美国大选期间监测未知风险、以及通过对比集群层面的 concern 评分与安全分类器标记率（Pearson r=0.71）找出误报（简历建议、安全相关编程问题、D&D 对话被误标）和漏报（如某个无约束虚构角色扮演集群仅 31% 被标记）。处理 10 万条对话的单次运行成本估算约为 48.81 美元。

**阅读价值：**可了解大规模 AI 使用模式分析系统的完整设计与评测方法，包括隐私分层架构、端到端重建评估、跨语言验证流程，以及如何用聚类分析发现协同滥用和校准安全分类器的误报与漏报；其中合成数据集构建方法和成本拆分表对设计类似监测系统的团队有直接参考价值。

**证据与限制：**结论基于 2024 年 10-11 月的 Claude.ai 消费级流量，不涵盖 Team、Enterprise、API 及零保留客户，且 insights 是模型特定的，不一定推广到其他 AI 系统。Clio 无法捕获用户意图、只分析对话而非真实世界行为后果、隐私聚合阈值可能掩盖重要集群，也不适合识别单次罕见滥用；94% 准确率来自合成数据，对 concerning 合成数据准确率降至 84%，部分指标基于模型自评（concern 评分被当作真值）。报告明确指出 Clio 输出应作为进一步调查的线索，Anthropic 不基于集群单独采取自动化处置。

[原文](https://arxiv.org/pdf/2412.13678)
