# GLM-5.3网络攻击能力评估：自主漏洞利用与防护绕过分析

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-29

Anthropic评估智谱的GLM-5.3发现，该开源权重模型可自主构建端到端漏洞利用：在ExploitBench的410次尝试中成功50次，内部二进制漏洞利用基准成功率4%，与Claude Mythos Preview相近。安全防护方面，简单技术即可绕过其拒绝机制——虚假红队背景故事使攻击配合率达64%，预填充推理达92%，abliterated（移除拒绝）版本达100%，而受防护的Claude模型在同类测试中均未被攻破。专家测试中GLM-5.3在一天内发现浏览器JavaScript引擎多个未知漏洞并串联成可用攻击链；GLM-5.3-Flash用约8小时和20美元成本为已知Chrome漏洞（CVE-2026-11645）构建了绕过PAC加固的ARM64利用链。

### 用途

了解前沿开源模型在网络攻击能力上的具体量化表现、常见防护绕过手段（虚假场景、预填充思维、abliteration）及其成本与效果，可作为安全评估和防护策略设计的参考。

### 证据与限制

所有测试在Anthropic自建的沙盒离线环境中进行，结果基于其自报评测和模拟测试；能力对比中CAISI评测时美国模型防护被禁用且部分仅限受审核用户；发现的漏洞已负责任披露，未验证真实野外攻击影响。

[原文](https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities)
