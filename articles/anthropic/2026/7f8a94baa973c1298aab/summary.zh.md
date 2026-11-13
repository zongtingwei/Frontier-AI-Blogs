---
article_id: 7f8a94baa973c1298aab
source_content_hash: 3518f8462e998159af320fb2f209c9c5af2de4205f5028fb618ef0bb87de3b55
generated_at: '2026-11-13T15:42:22+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 3518f8462e998159af32
source_anchor: These manually verified counts serve as a reference standard
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:22+00:00'
  source_content_hash: 3518f8462e998159af320fb2f209c9c5af2de4205f5028fb618ef0bb87de3b55
---

# 确定性病毒数据访问如何提高科学智能体检索可靠性

报告研究科学智能体检索公共病毒序列数据时的准确性与可重复性，构建人工核验的 VirBench，包含覆盖40种病原体的120条查询，每条组合1至9项筛选条件，以 NCBI Virus 网页查询所得数量为参考，对六种智能体分别重复评估三次。作者提出确定性检索工具 gget virus，通过统一查询语义、分阶段处理元数据与序列及故障恢复减少检索偏差；当时各智能体未被要求使用该工具时，平均准确率为16.9%至91.3%，明确要求使用后升至90.0%至99.7%，重复运行稳定性为0.92至1.00，运行时间和工具调用次数通常也有所减少。另在24小时重复压力测试中，工具每条查询的存储量中位数为0.4 MB，两种基线分别为2.2和2.6 MB，同时提供更多元数据字段；这些结果衡量的是检索数量匹配和资源使用，部分失败或无法解析的智能体运行被重试或排除，并不证明下游生物学发现或临床效果。

**阅读价值：**可用于设计科学智能体的数据访问评测：分别检查查询结果准确率、重复运行稳定性、资源消耗及工具输出被错误再处理的问题，为可追溯的数据集构建和检索质量审计提供参考。

**证据与限制：**确定性以数据库状态固定为前提，工具仍依赖远程服务、网络及上游注释质量；数量匹配不能单独证明返回记录身份完全正确。完整 VirBench 未公开，限制独立复核；模型结果属于当时版本与评测设置的快照，失败运行的处理也影响指标解释。残余错误包括参数使用错误和不必要的后处理，不能据此认定智能体已能可靠完成整个科研流程。

[原文](https://arxiv.org/pdf/2606.06749)
