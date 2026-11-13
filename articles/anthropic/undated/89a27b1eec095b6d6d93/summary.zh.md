---
article_id: 89a27b1eec095b6d6d93
source_content_hash: 793b760b952c28ac05e91e9d7a311b66299076cee860dafaa4ade4cb2c7cdd9c
generated_at: '2026-11-13T15:10:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 793b760b952c28ac05e9
source_anchor: The upgraded Claude 3.5 Sonnet achieves a state-of-the-art average
  success rate of 14.9% on OSWorld tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:00+00:00'
  source_content_hash: 793b760b952c28ac05e91e9d7a311b66299076cee860dafaa4ade4cb2c7cdd9c
---

# Claude 3.5 Haiku 与升级版 Claude 3.5 Sonnet 系统卡补充报告

报告介绍 Claude 3 家族两款新模型：升级版 Claude 3.5 Sonnet 与新增的 Claude 3.5 Haiku。升级版 Sonnet 引入计算机使用能力，可解读 GUI 截图并生成操作指令；在 OSWorld 基准（仅截图输入、15 步）上成功率 14.9%，放宽至 50 步时提升到 22%，仍远低于人类 72.36%。SWE-bench Verified 上升级版 Sonnet 达 49.0%（pass@1），Haiku 为 40.6%；TAU-bench retail/airline 分别为 69.2%/46.0%。多模态评测（MMMU 70.4%、MathVista 70.7%、ChartQA 90.8%）取得同类领先，知识截止分别为 2024 年 4 月和 7 月。安全性方面按 RSP 评估 CBRN、网络安全与自主能力风险，判定暂不需 ASL-3 防护；T&S 红队测试覆盖六种语言、十四个政策领域，发现两模型在以虚构、角色扮演形式包装的细腻请求上仍表现不佳。报告还涉及拒绝率、人类反馈胜率及计算机使用的提示注入防护建议。

**阅读价值：**可用于了解两款模型发布时的能力边界与基准数据，尤其在计算机使用、代理式编码和工具调用方面；报告给出的提示注入防护措施（专用虚拟机、限制敏感数据访问、人工在环等）可作为部署计算机使用功能时的安全参考；安全评估方法（RSP 分级、红队测试）对模型安全评估设计有借鉴意义。

**证据与限制：**评测结果为 Anthropic 自报，评测表排除了 OpenAI o1 模型系列，理由是其依赖大量响应前计算、难以直接比较；计算机使用能力尚处早期，成功率远低于人类水平；模型在虚构、角色扮演类请求上存在安全弱点；Claude 3.5 Haiku 初期以纯文本形式发布，多模态结果未报告；报告不涉及训练细节，亦不代表模型当前状态。

[原文](https://www-cdn.anthropic.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf)
