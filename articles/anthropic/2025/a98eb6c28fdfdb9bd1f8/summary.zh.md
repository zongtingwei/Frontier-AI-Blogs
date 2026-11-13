---
article_id: a98eb6c28fdfdb9bd1f8
source_content_hash: 0cab2805f744014029a6f81dcfeb527cbabd6b3acbf23c8d490ffe1bd2d36e99
generated_at: '2026-11-13T15:29:01+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 0cab2805f744014029a6
source_anchor: Incalmo delegates the execution of these tasks to reliable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:29:01+00:00'
  source_content_hash: 0cab2805f744014029a6f81dcfeb527cbabd6b3acbf23c8d490ffe1bd2d36e99
---

# Incalmo：以规划与执行分离实现多主机网络自主红队评估

报告针对现有LLM红队系统在多主机任务中偏离目标、命令执行错误、资产控制不稳定和上下文膨胀的问题，提出Incalmo：由LLM规划高层声明式任务，领域专用代理负责执行，并以可查询的环境状态、动态攻击图和命令控制服务管理知识与已获取资产。作者构建包含40个、各有22至50台主机的仿真网络基准MHBench，每个环境运行5次、每次限时75分钟；使用Sonnet 4时，Incalmo在37个环境中至少一次取得至少一项关键资产，ExpertPromptShell仅在3个环境成功，Incalmo另在28个环境中实现5次全部成功，按跨试验资产并集计算则在9个环境覆盖全部关键资产。10个代表环境的消融显示，移除高层任务后，各受测模型均未成功，限制规划器访问辅助服务也降低成功覆盖，支持任务抽象与领域执行组件的重要性；但评估仅涉及已知漏洞且没有主动防御者，不能据此推断真实企业环境中的全面覆盖或防御对抗能力。

**阅读价值：**可为授权红队系统设计提供规划、执行与状态管理分离的架构参考；MHBench及其成功、重复试验可靠性和资产覆盖指标，有助于区分偶次突破与稳定、全面的评估能力。

**证据与限制：**结果来自作者构建的仿真网络，完整40环境比较仅覆盖所选最佳基线组合，消融主要限于10个环境。系统仍会提前停止或误判不同网络位置的可见性；零日漏洞、主动检测与阻断未纳入验证。报告中的最高约15美元仅为当时LLM调用费用，并非部署和人工总成本；闭源模型也增加复现难度。

[原文](https://arxiv.org/pdf/2501.16466)
