---
article_id: 5f87fd9294cc3152f447
source_content_hash: 08976d9846ba42870a392c5e2cefc6d05898f12ca4cb7ebfe9be04b002b1a542
generated_at: '2026-11-13T15:10:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 08976d9846ba42870a39
source_anchor: GPT-Rosalind performs best with a problem-weighted normalized score
  of 0.576
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:18+00:00'
  source_content_hash: 08976d9846ba42870a392c5e2cefc6d05898f12ca4cb7ebfe9be04b002b1a542
---

# LifeSciBench：评估语言模型在生命科学真实专家级任务上的报告

报告介绍 LifeSciBench，一个由 750 个专家撰写任务组成的生命科学评测基准，覆盖七类科学工作流（证据处理、分析、设计与优化、科学推理、验证与运营、转化、科学沟通）和七个生物学领域，由 173 名具博士学位和产业经验的科学家编写，并经多轮专家审查与 453 名独立专家验证。每项任务附带提示、支持材料（如图像、序列、表格、PDF 等共 1,062 个）和专家评分细则，共 19,020 条评分标准，平均每任务 25 条。评测采用单轮设置，允许联网，按任务细则给分，报告归一化得分与 70% 通过阈值的任务通过率。结果显示 GPT-Rosalind 最佳，任务加权平均得分 0.576、通过率 36.1%，其后为 GPT-5.5（0.519/25.7%）、Gemini 3.1 Pro（0.515/23.6%）、GPT-5.4（0.479/20.7%）和 Grok 4.3（0.399/13.0%）。模型在转化和科学沟通类任务较强，但在需要附件证据的任务上通过率明显下降（GPT-Rosalind 从纯文本的 44.5% 降至 28.6%），精确序列/结构输出类标准成功率介于 18.0%–46.9%；171 个任务（22.8%）无任何模型通过。报告说明该基准为单轮、自包含任务评测，不代表真实多轮研究环境中的实际影响，且由 OpenAI 开发、评测含 OpenAI 模型，结果解读需注意机构背景。

**阅读价值：**可用于了解当前前沿模型在生命科学推理、证据处理、精确序列/结构输出等方面的能力边界；其工作流与领域分类、评分标准和模型强弱项分析，可作为构建或选择领域评测基准的参考框架。

**证据与限制：**基准为单轮设置，未测量多轮协作或真实研究部署中的影响；750 个任务无法覆盖生命科学全部问题类型；部分类别（如科学沟通）样本较小；由 OpenAI 开发且评测含其自有模型；任务与材料公开可能受许可和生物安全限制。模型得分反映任务级能力，非临床或实验疗效证据。

[原文](https://cdn.openai.com/pdf/b4299379-0a97-4ffa-8b9b-c3fbb299caa9/lifescibench_preprint.pdf)
