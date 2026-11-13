---
article_id: c41850b212e88f282029
source_content_hash: ae6d8a250f7d63a0d97af61a8903be467060f6b5c3378e887a233e9e46e45d4a
generated_at: '2026-11-13T15:44:07+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: ae6d8a250f7d63a0d97a
source_anchor: We fine-tune GPT models containing up to 12B parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:07+00:00'
  source_content_hash: ae6d8a250f7d63a0d97af61a8903be467060f6b5c3378e887a233e9e46e45d4a
---

# Codex 技术报告：代码训练、功能正确性评测与安全限制

报告研究从自然语言文档字符串生成独立 Python 函数：以过滤后的159 GB公开 GitHub代码微调最高120亿参数的 GPT模型，训练1000亿个词元，并加入连续空白专用词元以减少代码编码长度；随后利用编程竞赛题和持续集成测试提取的函数样本进行监督微调，得到 Codex-S。评测采用164道人工作题组成的 HumanEval，通过沙箱执行单元测试判定功能正确性，并以每题200次采样估计 pass@k；报告称 Codex单次生成通过率为28.8%，Codex-S为37.7%，后者在每题100个候选中至少一个通过测试的比例达77.5%，但按平均词元对数概率选出一个候选时仅为44.5%，表明候选覆盖率与实际选取能力存在差距。报告还发现 BLEU无法可靠区分正确与错误程序，长操作链和变量绑定会导致失败，带错误的上下文会增加生成错误；安全分析涉及不安全代码、偏见及过度依赖，并提出人工审查、输出控制和使用监测等缓解方向。

**阅读价值：**可用于设计代码生成模型的评测协议：以执行测试衡量功能正确性，采用无偏 pass@k估计，并分别报告单次生成、多候选覆盖和候选排序结果；任务分布适配与监督微调实验也为训练数据设计提供参考。

**证据与限制：**主要证据来自受限的 Python函数与编程题评测，通过有限单元测试不等于程序在所有输入下正确或安全，也不能直接推断真实工程生产率。部分安全分析针对未过滤的研究模型，不能代表生产产品；经济和劳动市场影响属于初步讨论，未提供实际效率提升的因果证据。

[原文](https://arxiv.org/pdf/2107.03374)
