---
article_id: 9d6af6cae33a93b6249b
source_content_hash: fb5edb76a563d151bf4d97a79460b2b5929ac609f37f6b240001990caf3a5ec5
generated_at: '2026-11-19T05:32:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fb5edb76a563d151bf4d
source_anchor: FunSearch (short for searching in the function space) combines a pre-trained
  (frozen) Large Lan-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:14+00:00'
  source_content_hash: fb5edb76a563d151bf4d97a79460b2b5929ac609f37f6b240001990caf3a5ec5
  reading_scope: full_text
---

# FunSearch 技术报告：用大语言模型程序搜索发现数学新结果

报告介绍 FunSearch，一种将预训练冻结的 LLM（默认为基于 PaLM2 的 Codey，未微调）与自动化评估器结合的进化式程序搜索方法。系统采用程序骨架（只演化 priority 等关键函数）、best-shot 提示（每条提示合并 k=2 个已采样程序）、岛屿模型程序数据库维持多样性，并以分布式方式运行（约15个采样器、150个CPU评估器），总采样量约10^6量级。在极值组合学的 cap set 问题上，FunSearch 在 n=8 维发现规模512的更大 cap set，并通过解读发现 I(12,7) 对称可容许集，进而搜索对称集合，得出 I(15,10) 与部分 A(24,17)（规模237984），把 cap set 容量下界从2.2180提升到2.2202，为20年来最大改进；另在在线装箱问题上发现优于 first fit 与 best fit 的启发式（Weibull 10k 上超出下界仅0.32%）。附录还报告了循环图 Shannon 容量与 corners 问题的新下界。

**阅读价值：**可了解 LLM+进化搜索的具体系统设计（骨架隔离、岛屿模型、best-shot 提示、分布式部署）及其在开放数学问题与算法设计中的实际效果；发现的程序与消融、统计鲁棒性分析可用于借鉴复现类似程序搜索流水线，或研究组合构造的对称性线索。

**证据与限制：**方法适用于具备高效评估器、丰富打分信号且可提供骨架的问题；定理证明生成等缺乏丰富评分信号的问题不在范围内。结果具有随机性：n=8 规模512 cap set 仅在140次实验中约4次出现，部分问题需多次重复运行。成本估计为单次实验约800–1400美元、250–500 kWh（基于 Google Cloud 的估算）。装箱结果基于 OR-Library 与 Weibull 模拟数据，非真实生产环境验证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/Mathematical-discoveries-from-program-search-with-large-language-models.pdf)
