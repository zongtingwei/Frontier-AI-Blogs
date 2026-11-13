---
article_id: aeb570ef37f3e1be6cd6
source_content_hash: 26c64f926abfadd41f0d9ed99cba8dc2f50898d9eb5b8bec51c7898ad2a6360d
generated_at: '2026-11-13T15:46:12+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 26c64f926abfadd41f0d
source_anchor: We train a student on nonsensitive and unlabeled data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:12+00:00'
  source_content_hash: 26c64f926abfadd41f0d9ed99cba8dc2f50898d9eb5b8bec51c7898ad2a6360d
---

# PATE：通过教师集成与半监督知识迁移保护训练数据隐私

报告提出 PATE：把敏感训练数据划分为互不重叠的子集，分别训练教师模型，对各类别票数加入拉普拉斯噪声后仅返回获胜标签，再用这些标签与非敏感未标注数据训练学生；教师及其参数不公开，学生参数可以公开，部署后的学生查询不再增加这部分训练隐私损失。其生成式变体 PATE-G 使用 GAN 半监督学习减少教师查询，并通过利用教师投票共识的矩会计分析收紧隐私界限：在250个教师的设置下，MNIST 学生以100次标签查询达到98.00%准确率及(2.04, 10⁻⁵)差分隐私界限，SVHN 学生以1,000次查询达到90.66%及(8.19, 10⁻⁶)，对应非隐私基线为99.18%和92.80%。附录还用随机森林在 Adult 和糖尿病再入院数据上展示适用性，但图像实验依赖额外非敏感数据，MNIST 最终仅用1,000个样本评估，且报告中的隐私预算未计入安全公开数据依赖预算估计所需的额外开销。

**阅读价值：**可用于比较教师集成知识迁移与直接私有化训练的设计取舍，重点考察教师数量、投票共识和标签查询量如何共同影响准确率与隐私预算；随机森林实验为非神经网络任务提供方法参考。

**证据与限制：**形式化邻接关系以单个训练样本变化定义，不能直接视为多条记录属于同一用户时的用户级保证；需要足够数据支撑多个互斥训练子集。医学数据结果属于回顾性分类评测，不是临床效果验证；不同基线与测试划分也限制横向比较。

[原文](https://arxiv.org/pdf/1610.05755)
