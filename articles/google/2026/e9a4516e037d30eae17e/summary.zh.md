---
article_id: e9a4516e037d30eae17e
source_content_hash: e12acbaafa3b6e3821c2bd3c85f9b6e05c710225c6e54afebf50894774dadcbf
generated_at: '2026-12-02T01:47:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e12acbaafa3b6e3821c2
source_anchor: Across 12 manually curated benchmarks spanning the natural, physical,
  and social sciences
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:47:48+00:00'
  source_content_hash: e12acbaafa3b6e3821c2bd3c85f9b6e05c710225c6e54afebf50894774dadcbf
  reading_scope: full_text
---

# Gemini科学数据集自动整理技术报告：dataset-curator技能与跨学科基准评测

报告介绍 dataset-curator，一套运行在 Google Antigravity 智能体平台上的技能包与交互式表格查看器，通过协作式范围界定、JSON schema 定义、PubMed/Europe PMC/OpenAlex/arXiv 文献检索、PDF/DOCX/XLSX 等补充材料解析、并行子智能体抽取及确定性溯源校验，将文献数据整理为可直接分析的表格，每条记录附带可点击定位到源文件的逐字引用。评测覆盖 12 个人工整理基准（共 1,036 篇开放获取论文、56,714 条 ground-truth 行），以精确率、召回率和 F1 评分：多论文批量模式下 Gemini 4 Carbon 与 Claude Fable 5.2 达 0.65–0.68 F1，Gemini 4 Neon 达 0.61–0.63，比 Gemini 3.5 Flash（0.12–0.13）提升近五倍；单篇与批量的性能差距从 3.5 Flash 的 40% 以上收窄到 Carbon/Fable/Astra 的约 5%。成本方面 Neon 每篇约 $0.22–$0.38，显著低于 Carbon（$1.05–$1.19）和 Fable（$1.30–$1.71）。案例研究中，模型对斯里兰卡 Sabaragamuwa 大学专家整理的六篇豆科基因关联论文数据达到 0.80–0.91 召回、0.66–0.78 精确率（两位人类整理员之间一致性为 0.60 F1）；端到端工作流从 245 篇文献中整理出 299 个基因（902 条关联记录），经共线性比对为 Bambara groundnut 缩短蒸煮时间筛出 31 个候选直系同源基因，供后续因果验证。

**阅读价值：**科研人员可据此搭建基于 Antigravity 的文献数据自动整理流水线，用于系统性综述数据抽取、跨物种基因—性状关联汇总等任务；基准与评分细则（附录 A）公开可复现，便于自行评估所选模型的抽取精度与每篇成本后做性价比选型；案例提示词展示了多队列布尔检索、表格前向填充等可借鉴的抽取规则设计。

**证据与限制：**评测仅限开放获取文献和 12 个基准，最高准确率约 0.65–0.68 F1，仍需人工校验；整理农业实践等本体不一致字段比蛋白质序列更易出错；专家 ground truth 本身存在错误与整理员间分歧；案例中 31 个候选基因属计算优先级排序参考，未做湿实验或 CRISPR 因果验证；价格与 harness 版本固定于 2026 年 12 月 1 日前后，报告自述可能变动；两个模型在无技能框架时曾触发安全拒答导致对应基准缺失。

[原文](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf)
