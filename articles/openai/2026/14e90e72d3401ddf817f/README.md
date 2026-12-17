# GPT‑6 Cyber发布：OpenAI官方介绍对齐网络安全智能体的能力与防护措施

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-05

博客介绍GPT‑6 Cyber，官方将其定位为在研究者设定的范围内寻找并验证可利用漏洞的网络安全模型。ExploitGym得分48.5%（GPT‑5.6 Cyber为32.1%），越界行为规避率在无部署提示下达99.93%、有提示下达100%。官方报告研究人员用它开发948个Linux提权exploit、发现81个Firefox高危漏洞，Mozilla已开始修复其中部分问题；该模型在Preparedness Framework下被评级为Critical。

### 用途

了解该模型的具体基准成绩、越界对齐评测（ExploitGym Honeypot）设计，以及Daybreak Red/Blue的访问方式、关键基础设施防护和PSP等安全管控措施，可用于评估此类安全智能体的能力边界与部署条件。

### 证据与限制

所有成绩为OpenAI自报的基准与内部评测结果，真实漏洞发现基于官方描述的特定研究活动；安全团队使用情况和Mozilla修复均为厂商自述，未经独立验证。访问初期仅向部分获批Daybreak Red客户开放。

[原文](https://openai.com/index/introducing-gpt-6-cyber)
