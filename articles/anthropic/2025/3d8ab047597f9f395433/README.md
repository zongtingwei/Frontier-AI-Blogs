# Anthropic与CMU研究：LLM配合网络攻击工具包Incalmo可执行多阶段攻击

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-13

Anthropic与卡内基梅隆大学CyLab开发了名为Incalmo的网络攻击工具包，将LLM的攻击思路转换为具体计算机命令。在六个LLM、十个模拟网络的测试中，配备Incalmo的模型完全攻陷10个网络中的5个、部分攻陷4个，而在无Incalmo时几乎全部失败；测试包括对Equifax数据泄露和Colonial Pipeline攻击场景的高保真模拟，所有模型在Equifax模拟中至少取得部分成功。

### 用途

了解非安全专用LLM在配备工具后可自主完成包含初始入侵、横向移动和数据窃取的多阶段攻击的能力水平，可用于评估LLM网络安全风险评估方法与自动化渗透测试的可行性。

### 证据与限制

攻击仅利用已知漏洞而非发现新漏洞；部分Incalmo工具为研究场景专门构建；模拟网络缺少主动防御，更易被攻陷；结果基于仿真环境，不等于真实网络中的表现。

[原文](https://www.anthropic.com/research/cyber-toolkits)
