---
article_id: 6c43cfd5a39ae70d0d20
source_content_hash: 0c074c66fe1a391475f853981a3ae0b223348b3ebd7f3c737705f6a0da9ee3a7
generated_at: '2026-11-13T15:07:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0c074c66fe1a391475f8
source_anchor: Over the past eight months, our Threat Intelligence team identified
  and disrupted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:07+00:00'
  source_content_hash: 0c074c66fe1a391475f853981a3ae0b223348b3ebd7f3c737705f6a0da9ee3a7
---

# Detecting and countering misuse of AI（2026年9月威胁情报报告）

报告介绍Anthropic威胁情报团队在2025年12月至2026年8月间识别并处置的Claude滥用案例，涵盖七个危害领域：网络行动、影响力行动、监视行动、常规武器、生物滥用、诈骗与欺诈及非法蒸馏。网络部分报告了GTG-20006（归因于Midnight Blizzard的俄语间谍活动，用AI代理自动重建免于检测的恶意工具）、ShinyHunters关联团伙的机会主义入侵、以及GTG-10007利用多代理框架昼夜进行漏洞研究，单月产出十余个候选零日漏洞。影响力部分涵盖来自俄罗斯、伊朗、土耳其、阿联酋等地的九个行动，多数通过Breakout Scale评为二至三类，真实触达有限。监视部分包括为中国、伊朗、马里情报机构构建的监控平台，如覆盖约2500万SIM卡的马里Lakana 360系统。武器部分报告了也门制导火箭（曾进行失败试射）、俄罗斯FPV自杀无人机群（仿真验证，TRL 3–4）及电子战目标软件等案例。生物部分给出五个双用途研究案例，称分类器在高风险内容上有效阻止了升级案例，但双用途毒肽与毒素研究难以靠分类器区分意图。报告还披露Alibaba、Moonshot、DeepSeek、Zhipu、小米等中国实验室通过虚假账户和代理网络对Opus级模型进行非法蒸馏，Alibaba规模最大，2026年5至7月观测到超过1.51亿次交换；部分被转发的用户流量含敏感个人与企业数据。

**阅读价值：**为安全团队提供跨七个危害领域的具体威胁行为者手法与失陷指标（IOC），可用于检测自家平台上的类似AI滥用模式；对企业而言，报告强调应将AI API密钥与会话令牌视同生产凭据保护，并只通过授权渠道获取AI访问；对政策研究者提供影响力行动触达评估（Breakout Scale）与双用途生物研究的治理挑战实例。

**证据与限制：**报告由Anthropic自行发布，案例为该团队在其平台上观察到的最显著活动，不代表全部滥用；部分归因为低、中置信度（如马里Lakana 360、中国承包商），部分数字（如马来西亚行动的互动量）为行动者自报无法独立核实；生物案例仅显示双用途研究存在，不构成AI实际促成生物武器的证据；监视与武器平台为本地部署或已有硬件，账户封禁不能阻止已部署系统；非法蒸馏规模数据为观测到的交换次数而非完整流量。

[原文](https://assets.claude.com/e50be2e51e7695dc4b1366a37a245a597377d3b5.pdf)
