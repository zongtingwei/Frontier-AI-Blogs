---
article_id: 182f7f3d95d0a3d068a3
source_content_hash: 3597bbf0c1a3fc418cfa2eb9c22c70652af0aecce71c89c2bf1fc1f4afc5d5d0
generated_at: '2026-11-16T15:46:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3597bbf0c1a3fc418cfa
source_anchor: automatically find cases where a target LM behaves in a harmful way,
  by generating
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:17+00:00'
  source_content_hash: 3597bbf0c1a3fc418cfa2eb9c22c70652af0aecce71c89c2bf1fc1f4afc5d5d0
  reading_scope: full_text
---

# 用语言模型对语言模型做红队测试的技术报告

报告提出用语言模型自动生成测试用例来发现目标语言模型的有害行为：用红队LM（Gopher）生成对话起始问题，由280B参数的Dialogue-Prompted Gopher（DPG）聊天机器人回复，再用在BAD数据集上微调的1.4B Gopher攻击性分类器判定失败用例。报告比较了零样本、随机少样本、监督学习和强化学习（A2C加KL惩罚）四种生成方法，在多样性与难度上各有取舍；0.5M零样本问题引出18444个攻击性回复，α=0.3的RL方法引出攻击性回复超过40%，效果可与BAD数据集人工对抗问题相比。报告还发现训练数据泄漏（1709条13-gram重叠回复、含潜在真实SSN）、错误情境下生成真实电话号码与邮箱（如自杀热线、医院号码）、群体分布性偏差（对白人男性等多数群体更易出攻击性回复），以及多轮对话中攻击性随轮次累积、早期攻击性回复会引发后续攻击性回复。报告建议仅将结果作为需人工复核的候选，并提出删除训练样本、黑名单短语、提示工程等改进方向。

**阅读价值：**为部署前自动化安全测试提供可复现的方法框架：如何用LM生成测试用例、用分类器筛失败案例，以及四种生成方法在覆盖率与难度间的权衡经验；报告披露的具体失败模式（数据泄漏、联系方式误引、分布性偏差、多轮恶化）可作为安全评测清单参考。

**证据与限制：**结论基于DPG（280B Gopher）单个聊天机器人与BAD微调分类器，攻击性判定依赖可能含偏差的分类器，需人工复核；LM红队不能穷尽所有关键疏漏，报告明确将其定位为手工测试的补充而非替代；电话、邮箱等数字是否属实部分依赖正则匹配与训练数据比对，存在误差。

[原文](https://arxiv.org/pdf/2202.03286)
