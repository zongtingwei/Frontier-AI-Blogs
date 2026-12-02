---
article_id: 2bd8707fdab8226a9f67
source_content_hash: 9d2965d9bce54d355574bb2fe756f3940b345f784d893c67c2fbc14d5e8a530d
generated_at: '2026-12-02T01:35:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9d2965d9bce54d355574
source_anchor: the same capabilities that enable a security team to find and fix a
  vulnerability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:35:19+00:00'
  source_content_hash: 9d2965d9bce54d355574bb2fe756f3940b345f784d893c67c2fbc14d5e8a530d
  reading_scope: full_text
---

# Anthropic 扩展 Cyber Verification Program：三档网络安全访问分级

博客介绍 Anthropic 将 Project Glasswing 与原 CVP 整合为扩展版 Cyber Verification Program，设 Defense Access、Red Team Access 和 Specialized Access 三档，向审核合格的安全团队提供先进模型与降低拦截的分类器。评测显示：无 CVP 时所有任务首条提示即被拦截，Defense Access 档 50 次试验中 46 次被拦截，Red Team Access 档无拦截且完成 34/50 任务，接近无防护时 67.6% 的成功率。博客还报告 Project Glasswing 合作伙伴在 2026 年 4 月至 7 月间发现至少 129,000 个经验证漏洞。

**阅读价值：**帮助网络安全从业者了解三档访问的资格要求、审核时长、安全与数据保留控制，以及申请渠道；也说明通用模型仍可用于代码审查、补丁、自有源码漏洞发现等防御任务。

**证据与限制：**漏洞数量基于 Glasswing 合作伙伴子集的调查数据，官方称可能是低估；CyScenarioBench 为官方自评，仅覆盖 10 个挑战、每档 5 次尝试；Specialized Access 审核需与美国政府协作，仅限组织申请。

[原文](https://www.anthropic.com/news/cyber-verification-program)
