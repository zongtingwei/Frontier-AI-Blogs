---
article_id: 6c43cfd5a39ae70d0d20
source_content_hash: 988e7eaebe44e1966c2b71436d6be6ebc562db49c4b05764e3a4c9f5a2293b0d
generated_at: '2026-12-21T02:00:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 988e7eaebe44e1966c2b
source_anchor: identified and disrupted operations in which threat actors tried to
  use Claude for malicious activity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-21T02:00:23+00:00'
  source_content_hash: 988e7eaebe44e1966c2b71436d6be6ebc562db49c4b05764e3a4c9f5a2293b0d
  reading_scope: full_text
---

# Anthropic 威胁情报报告（2026年9月）：AI 滥用的检测与反制

报告为 Anthropic 威胁情报团队发布的 System/Model Card 型技术报告，覆盖 2025 年 12 月至 2026 年 8 月间其发现并处置的恶意使用 Claude 的活动，分七个领域：网络行动、影响力行动、监视行动、诈骗与欺诈、常规武器、生物滥用和非法蒸馏。网络部分包括疑似俄方情报组织 GTG-20006 用 AI 自动化重建规避检测的恶意软件、疑似 ShinyHunters 关联团伙的凭证收割与勒索（一次供应链入侵约 34 小时内导出逾 2,100 组 Azure AD 令牌）、以及长沙背景团伙 GTG-10007 的自主漏洞挖掘流水线（一个月内产生十余个疑似零日发现）。影响力部分详述来自俄罗斯、伊朗、土耳其、海湾、孟加拉、肯尼亚和阿联酋等九个案例，多数真实触达有限（Breakout Scale 多为二至四级）。监视部分涉及商业间谍软件厂商、伊朗与中国相关行为体用于画像、招募和维稳监视。武器部分覆盖制导火箭实弹测试、无人机群和电子战软件等六案。生物部分给出五个双用途研究案例，并强调分类器无法同时服务合法研究并阻止滥用的困境。非法蒸馏部分指控阿里巴巴、月之暗面、深度求索、智谱、小米、商汤和 MiniMax 等中国实验室通过代理网络和欺诈账户大规模提取 Claude 思维链，其中阿里巴巴活动在 2026 年 5-7 月观测到逾 1.51 亿次交互。所有案例均已封禁账户、改进防护并与行业及当局共享情报。

**阅读价值：**为安全研究者、AI 开发者和政策制定者提供七类 AI 滥用的具体战术、技术与流程（TTP）、威胁行为体指标（IP、域名、Telegram ID 等）、以及蒸馏攻击的技术细节，可用于改进平台检测规则、企业凭证保护（尤其 AI API 密钥管理）和跨行业威胁情报共享。

**证据与限制：**所有发现仅基于 Anthropic 自身平台的可见性，活动离开其平台后的真实影响多依赖开源核实且常无法确认；多数影响力行动的真实触达很低；部分归属（如 GTG-14010 的承包商身份）置信度仅为低或中；生物案例不指名机构与个人，且报告自承其模型在这些案例中的实际增益有限；武器案例多为开发阶段，无证据表明已部署可用武器；蒸馏规模为 Anthropic 单方观测计数，指控未经涉事实验室独立证实。

[原文](https://assets.claude.com/3e20b22f7b265665c2acf86ed3738f6c8ef83337.pdf)
