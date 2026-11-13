---
article_id: 7bb0924e59cc780cc3b7
source_content_hash: 06ec47aa79e56ca81e7f16e16eb721e0786fac8e1ff63cc704269dbf56d12c32
generated_at: '2026-11-13T15:47:57+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 06ec47aa79e56ca81e7f
source_anchor: Each question includes a scoring rubric with multiple independent and
  objectively assessable items,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:57+00:00'
  source_content_hash: 06ec47aa79e56ca81e7f16e16eb721e0786fac8e1ff63cc704269dbf56d12c32
---

# FrontierScience报告：专家级科学推理的双轨评测

报告提出覆盖物理、化学与生物学的FrontierScience，分为竞赛短答案与博士级研究子问题两条轨道，由42名国际竞赛奖牌获得者或国家队教练、45名科研专家参与出题，通过独立同行审查与复审，从超过500道竞赛题和200道研究题中筛选公开金标准集，包含100道竞赛题及三学科均分的60道研究题。评测不使用浏览功能，由高推理强度的GPT-5判定答案等价性或按研究题的10分细则评分，研究题至少得7分才计为成功，竞赛与研究成绩分别平均20次和30次独立试验；多数推理模型采用high设置，GPT-5.2采用xhigh，官方报告其两轨成绩为77%和25%，Gemini 3 Pro竞赛成绩为76%，GPT-5研究成绩同为25%。这些结果显示受约束科学解题与开放程度较高的研究子任务之间仍有明显差距，错误涉及推理、专门概念理解、计算和事实准确性，但题目仅限文本，未测湿实验、真实研究产出或提出新方向的能力，也未建立人类答题基线。

**阅读价值：**可用于比较模型在科学短答案与研究子问题上的表现，并借助逐项评分定位中间推理失误；其专家出题、交叉审查及保留未公开题目的流程，也可供设计领域评测时参考。

**证据与限制：**研究轨道依赖实验性评分细则及模型裁判，25%表示达到7分门槛的成功率，并非平均得分或真实科研完成率。出题时筛除内部模型易答题可能带来选择偏差，模型推理强度也不完全一致；缺乏人类基线、多模态与实验环境验证。

[原文](https://cdn.openai.com/pdf/2fcd284c-b468-4c21-8ee0-7a783933efcc/frontierscience-paper.pdf)
