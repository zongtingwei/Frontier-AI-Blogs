---
article_id: 92dc5133d1dff29ab264
source_content_hash: 70b1fc496c2b2578490266d804cfaebd3676187f4eb8efea3bbf981574a7a3af
generated_at: '2026-11-16T15:48:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 70b1fc496c2b25784902
source_anchor: Google observed 97 zero-day vulnerabilities exploited in-the-wild in
  2023, over 50 percent more than 2022
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:29+00:00'
  source_content_hash: 70b1fc496c2b2578490266d804cfaebd3676187f4eb8efea3bbf981574a7a3af
  reading_scope: full_text
---

# Google TAG 与 Mandiant 2023 年在野零日漏洞利用年度回顾报告

报告首次整合 Google 威胁分析组（TAG）与 Mandiant 的分析，统计2023年共97个在野利用的零日漏洞，较2022年的62个增长超过50%，但低于2021年106个的纪录。其中61个针对终端用户平台与产品（移动设备、操作系统、浏览器及应用），36个针对企业级技术（如安全软件与设备），后者较上年增长64%，主要由安全软件和设备（如 Barracuda、Cisco、Ivanti、Trend Micro 产品）的利用推动。关键发现包括：厂商漏洞缓解投入见效——2023年 Chrome 首次未出现在野 use-after-free 零日，苹果 Lockdown 模式可阻止多数 iOS 利用链；第三方组件与库成为主要攻击面，如 CVE-2023-4863/CVE-2023-41064 与 libvpx 的 CVE-2023-5217 影响多个浏览器；商业监控厂商（CSV）贡献了已知针对 Google 产品和 Android 生态零日利用的75%（13/17），以及浏览器与移动设备全部37个零日中超过60%的利用；PRC 支持的攻击组织利用了12个零日（2022年为7个），为归因各国中最多，包括 UNC4841 利用 Barracuda ESG 两个漏洞和 UNC3886 利用 Fortinet、VMware 漏洞；经济动机攻击者占10个零日（约17%），其中 FIN11 利用三个，四个勒索软件家族共利用四个零日（Nokoyawa 关联组织利用 CVE-2023-28252 和 CVE-2023-23376 两个，Akira 与 LockBit 分别利用 CVE-2023-20269，Magniber 利用 SmartScreen 绕过 CVE-2023-24880）。报告建议高风险用户启用 iOS Lockdown 模式、Pixel 8 的 MTE、Chrome HTTPS-First 模式并禁用 v8 Optimizer。

**阅读价值：**可用于了解2023年在野零日利用的总体规模、平台分布与威胁行为者格局，评估厂商缓解措施（MiraclePtr、Lockdown 模式、V8 heap sandbox、MTE 等）的实际防护效果，为企业选择安全产品和制定补丁响应流程提供参考依据。

**证据与限制：**数据来自 Google TAG 与 Mandiant 的自有研究、事件调查及可靠公开来源，团队已做去重处理，与往年报告数字不可直接比较；部分漏洞的动机与归属依赖归因分析，58个漏洞中仅完成动机归因，仍有大量漏洞归属不明；历史事件数字可能因后续取证调查而调整；报告反映 Google 一家的观测视角，不代表全部在野利用情况。

[原文](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Year_in_Review_of_ZeroDays.pdf)
