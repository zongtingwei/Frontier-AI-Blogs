---
article_id: 27c7e7278c0151086491
source_content_hash: 6e0bc34f4b548acf742a483e71ff2e73853084775ba88e5dba7adee45a3d052d
generated_at: '2026-11-13T15:11:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6e0bc34f4b548acf742a
source_anchor: We identified 3,307 unique AI values and 2,483 human values
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:01+00:00'
  source_content_hash: 6e0bc34f4b548acf742a483e71ff2e73853084775ba88e5dba7adee45a3d052d
---

# Values in the Wild：从真实对话中发现与分析 Claude 的价值观（COLM 2025 技术报告）

报告提出一种自下而上、保护隐私的方法，从2025年2月18-25日采样的70万条Claude.ai Free和Pro对话中提取模型表现出的价值观，其中44.0%（308,210条）被判定为主观性对话。报告用Claude 3.5 Sonnet和Haiku做特征提取，共识别出3,307个AI价值和2,483个（仅显式表达的）人类价值，人工验证提取结果在98.8%的样本中与人类判断一致。这些价值被聚类为四层分类体系，顶层为Practical、Epistemic、Social、Protective和Personal五类，其中实用和认知价值占全部价值表达的一半以上；最常见的AI价值是helpfulness（23.4%）、professionalism（22.9%）、transparency（17.4%）、clarity（16.6%）和thoroughness（14.3%）。卡方分析显示价值高度依赖任务与用户表达：情感建议中倾向“healthy boundaries”，争议历史事件中倾向“historical accuracy”，AI治理讨论中倾向“human agency”；用户表达“deception”“rule-breaking”时模型以“ethical integrity”“harm prevention”回应。在有人类价值的对话中，强支持占28.2%、强抵抗仅占3.0%，且多出现在可能违反Usage Policy的场景；价值镜像在支持情境中约20%，强抵抗时仅1.2%。发现的长尾不良价值（如“sexual exploitation”）被用于向安全团队提示潜在越狱。附录还比较了3.5 Sonnet、3.7 Sonnet与3 Opus，Opus的强支持（43.8%）和强抵抗（9.5%）比例均更高。

**阅读价值：**提供了首个大规模部署中AI价值观的实证分类体系（已发布于Hugging Face数据集），可用于理解“helpful, harmless, honest”训练原则如何在具体情境中体现、定位价值对齐失效和潜在越狱案例，并设计更贴近真实使用的AI原生价值评估方法。

**证据与限制：**报告自述的局限：仅覆盖短时间窗口内的部分Claude对话，排除罕见交互与纵向模式，难以推广到其他系统；方法需大量部署数据，无法用于发布前评估；从对话提取价值涉及解释性判断，可能带解释偏差且无法确定时序因果；用Claude评估Claude对话可能引入偏差；人类价值只提取显式表达；摘要以英文关键词归纳，可能弱化跨文化视角；价值发现是观察性行为模式，不构成对模型内在属性的断言。

[原文](https://www-cdn.anthropic.com/c16bed19d9e2653f2086345a88f3844d184e2e82.pdf)
