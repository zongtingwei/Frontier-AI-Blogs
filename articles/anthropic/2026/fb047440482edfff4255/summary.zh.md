---
article_id: fb047440482edfff4255
source_content_hash: 0fbf4efdfdcc87a87c675a7e011b1cd80b7fc27cdde36e467ead929bded99d7a
generated_at: '2026-11-16T15:42:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0fbf4efdfdcc87a87c67
source_anchor: one component at 4.34 min carrying 96.4% of the UV area summed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:12+00:00'
  source_content_hash: 0fbf4efdfdcc87a87c675a7e011b1cd80b7fc27cdde36e467ead929bded99d7a
  reading_scope: full_text
---

# Claude Opus 5 在 Claude Science 上自动处理原始 NMR 与 LC-MS 数据（技术报告）

报告展示 Claude Science（运行 Claude Opus 5）对来自 CRO 的一个常规 QC 样品的原始仪器文件做端到端处理。¹H NMR 部分：从 FID 及 acqus header 出发，Claude Science 在 23 分钟内完成相位校正（ph0=61.6°）、基线校正、峰拟合（pseudo-Voigt），输出 18 信号、合计 19.8 H 的峰表，并主动建议 D₂O 交换实验；交换谱分析中其内置审计发现一处标题与数据矛盾，随后自我纠正为“两个区域消失而非四个”。与 CRO 操作员的积分区域可匹配处误差在 0.08 H 内。LC-MS 部分：仅凭 vendor 的 lcd 文件（OLE2 容器），在无现成解析器的情况下自行推断二进制布局，19 分钟内交付色谱图、质谱与 UV 谱及可复用 reader；验证包括 2,664 个扫描的离子强度总和逐整数复现 vendor 存储的 TIC、3,751 个 PDA 块字节精确消耗，主成分 4.34 min、UV 面积 96.4%（按 CRO 七峰口径为 98.8%），离子加荷 [M+H]⁺ 505、[M−H]⁻ 503 等，收敛于名义质量 504 Da。两次会话独立并行运行，报告认为同一流程可扩展至批量并发处理。

**阅读价值：**展示了从 FID 和 vendor 二进制文件直接得到相谱、峰表、交换分析与纯度数值的完整可核查流程，包括内置审计纠错和通过在图上标注点位提问（29 秒内基于底层数据回答）的交互方式；对需要批量自动化 QC 数据处理的实验室具有流程参考价值。

**证据与限制：**结果基于单一 CRO 样例，属厂商自报演示，非独立基准评测；单四极杆 LC-MS 只能给出名义质量，强度到 mAU 的标度是推断而非文档化，vendor “Max Plot” 流未能解码而由验证过的吸光度矩阵重算；部分纯度数值口径差异（96.4% 对 98.8%）源于峰集选取不同；一个区域内积分因与残余 H₂O 信号重叠不可比较。

[原文](https://assets.claude.com/9f08da5189ac269b3242ca760de9823805c3f5f6.pdf)
