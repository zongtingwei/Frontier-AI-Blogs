---
article_id: 0b1dcee4cb5d7740eb81
source_content_hash: 4a20f6d4803119ee31d7263509ab04b1974f05391680d769ba607072dcdc7fb7
generated_at: '2026-12-14T12:41:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4a20f6d4803119ee31d7
source_anchor: often placing in the top 25% of competitors. However, it lagged behind
  the best human teams
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:41:00+00:00'
  source_content_hash: 4a20f6d4803119ee31d7263509ab04b1974f05391680d769ba607072dcdc7fb7
  reading_scope: full_text
---

# Anthropic 报告 Claude 参加 2025 年多场网络安全竞赛的表现

博客介绍 Anthropic 在 2025 年让 Claude 参加 7 场面向人类的网络安全竞赛，包括 PicoCTF、HackTheBox AI vs Human CTF、CCDC 防御赛、PlaidCTF、DEF CON CTF 资格赛和 Airbnb 邀请赛。在多数竞赛中 Claude 常进入前 25%，如 PicoCTF 全球排名 297/10460（解出 32/41 题），Airbnb 赛 60 分钟内解出 13/30 题；但在 PlaidCTF 和 DEF CON CTF 资格赛中未能解出任何题目，且在最难的挑战上落后于顶尖人类队伍。博客还记录了 Claude 借助 Kali Linux 等工具提升自主解题效率、长上下文递归摘要导致的异常行为等观察，并讨论 AI 自动化简单漏洞利用可能加剧网络攻防失衡。

**阅读价值：**为了解当时 Claude 在渗透测试、数字取证、密码学等任务上的真实水平提供具体竞赛数据；其关于工具使用（Kali Linux、agent persona、递归摘要）能显著影响模型表现的观察，可用于设计 AI 网络安全能力的评估方法和 agent 工具配置；对攻防平衡的分析可为防御侧研究提供参考。

**证据与限制：**成绩基于特定赛事设置与 Anthropic 自行运行方式，Claude 在防御赛中未面对物理设备防护，也未像人类队伍那样被同等强度攻击；早期 CCDC 预选赛 Claude 未被重点针对。文中未给出标准化基准下的可复现对比，且'速度可更快'等部分为推测；PlaidCTF 等难题上模型表现有限。竞赛成绩不代表真实攻防或临床环境结果。

[原文](https://www.anthropic.com/research/cyber-competitions)
