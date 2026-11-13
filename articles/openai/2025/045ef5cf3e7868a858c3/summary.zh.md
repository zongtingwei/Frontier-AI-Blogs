---
article_id: 045ef5cf3e7868a858c3
source_content_hash: f78cb78caac8214d157c6c9045d81426c1fddca734ed19207f65dfca31478388
generated_at: '2026-11-13T15:31:12+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: f78cb78caac8214d157c
source_anchor: the model only earns the payout if all applicable tests pass.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:31:12+00:00'
  source_content_hash: f78cb78caac8214d157c6c9045d81426c1fddca734ed19207f65dfca31478388
---

# SWE-Lancer 报告：以真实自由职业软件任务评估模型能力与经济价值

报告提出 SWE-Lancer，将 Expensify 在 Upwork 发布、历史实际报酬合计100万美元的1,488项任务分为764项代码实现任务和724项技术方案选择任务；前者通过专业工程师三轮核验的 Playwright 端到端测试评分，全部相关测试通过才计入报酬，后者以原工程经理选择为参照，额外人工核验的一致率为99%。评测在断网容器中提供修复前代码库，主要采用单次尝试：当时表现最佳的 Claude 3.5 Sonnet 在公开 Diamond 子集的实现任务和方案选择任务上分别达到26.2%与44.9%，对应模拟报酬208,050美元，占可得500,800美元的41.5%，但多数任务仍未解决，轨迹分析显示模型常能定位相关文件，却遗漏跨组件根因和边界情况。提高推理投入使 o1 在该子集实现任务上的通过率由9.3%升至16.5%，多次尝试也改善表现；成本测算中，允许 o1 尝试五次后由人工处理失败任务可节省33.5%，但这一估算依赖快速识别正确解答，且单一代码库、历史报酬和潜在训练污染限制了外推。

**阅读价值：**可用于设计同时考查代码实现与技术方案判断的代理评测，参考其隐藏端到端测试、人工复核和按历史报酬加权的指标；也可比较推理投入、重试次数与人工接手策略的成本收益，作为研究参考。

**证据与限制：**结果属于特定模型版本、代理框架和任务集上的评测，模拟报酬并非模型实际接单收入，成本节省也不是企业部署实测。任务集中于单一仓库的缺陷修复，基础设施和从零开发覆盖不足；模型不能追问，主体设置不支持图像或视频输入。单次采样存在波动，公开任务可能进入训练数据；开源模型的初步结果仅使用一个随机种子及默认框架，能力可能未被充分发挥。

[原文](https://arxiv.org/pdf/2502.12115)
