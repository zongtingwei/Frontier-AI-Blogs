---
article_id: 8c20caf6eb257dd3b7bf
source_content_hash: e214bf8e470aee6ab91b23dc43584291efe3db7ff979ecc1e2a8225376a8c9dd
generated_at: '2026-11-16T15:48:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e214bf8e470aee6ab91b
source_anchor: The Framework is exploratory and based on preliminary research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:06+00:00'
  source_content_hash: e214bf8e470aee6ab91b23dc43584291efe3db7ff979ecc1e2a8225376a8c9dd
  reading_scope: full_text
---

# Google DeepMind《Frontier Safety Framework》1.0版技术报告

该报告是Google DeepMind发布的首个前沿安全框架，旨在应对未来基础模型强大能力可能带来的严重风险。框架核心是“关键能力水平”（CCL），即模型在没有额外缓解措施时可能构成较高风险的能力门槛，初始覆盖自主性、生物安全、网络安全和机器学习研发四个领域。框架包含三个组件：定义CCL、定期运行“早期预警评估”检测模型是否接近CCL，以及达标后应用缓解措施。评估频率设定为每6倍有效计算量或每3个月微调进展运行一次，早期预警评估需保证在模型达到CCL之前留有足够安全缓冲。缓解措施分两类：安全缓解（防止模型权重外泄）分0至4级，从行业标准控制到高信任开发环境和机密计算硬件；部署缓解（管理关键能力的访问与表达）分0至3级，从常规安全微调到要求红队验证的安全案例，最高级别“完全防止访问”的技术目前仍是开放研究问题。报告计划在2025年初前实施该框架，并预留了未达标时暂停部署或开发的处理方式。

**阅读价值：**可用于了解前沿AI实验室如何将负责任能力扩展原则转化为可操作流程，包括CCL阈值定义、评估触发频率设计、安全与部署缓解分级表，以及安全案例和红队验证的部署门槛；对设计类似能力评估和风险管理协议的机构具有参考价值。

**证据与限制：**报告明确说明框架是探索性的、基于初步研究，CCL和分析预计随认识加深而大幅演变；CCL基于预判性分析而非已发生风险的实证验证；部署缓解的最高级别技术上尚未实现；报告描述的是当时计划的协议，实际执行情况和后续修订不在此版报告中体现。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf)
