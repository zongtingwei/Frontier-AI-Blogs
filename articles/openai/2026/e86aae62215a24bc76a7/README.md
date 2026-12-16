# 动态怪机编程：GPT‑6 Cyber 在运行时自适应利用 NGINX HTTP/2 漏洞

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-15

博客介绍 OpenAI 提出的利用技术“动态怪机编程”（dynamic weird machine programming）：模型在漏洞利用运行过程中读取目标实时堆内存状态，结合 NGINX 源码推理并动态选择利用路径，而非依赖预先写死的脚本。在 Rocky Linux 高负载测试服务器上，针对 Ikotas Labs 发现的 NGINX HTTP/2 漏洞（CVE-2026-123007），硬编码利用在每次测试中均停止，而使用 GPT‑6 Cyber 的代理式利用在相同条件下每次都达成代码执行，且无需预知操作系统，还可在运行时判断 AVX-512 支持并实现信息泄露与远程代码执行。

### 用途

帮助安全团队重新评估漏洞的可利用性：在高风险漏洞的分流中引入 AI 辅助利用测试，记录成功率、副作用、目标覆盖范围和所需人工投入，据此修正 CVSS 评分和修复优先级；运营者应升级至 F5 发布的 NGINX 1.31.9 或 1.30.7 修复版本。

### 证据与限制

结果基于 OpenAI 自建测试环境中的单例漏洞（NGINX HTTP/2 堆漏洞），攻击成功率是官方自报，不代表对其他漏洞或真实生产环境同样有效；博客称该技术影响漏洞可利用性评估，但未提供跨漏洞的系统验证数据；CVE 编号与修复版本信息以 F5 官方发布为准。

[原文](https://openai.com/index/dynamic-weird-machine-programming)
