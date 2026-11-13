---
article_id: 3d8ab047597f9f395433
source_content_hash: e483d6add42e0b2a2e003ea3d6358c5cf930b80950c3a5ec843fd9756435eee7
generated_at: '2026-11-13T06:39:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 403cfbf3ca0ae7
source_anchor: A limitation of the research setup is the lack of active defenses on
  the simulated networks
validation: schema, Chinese text, exact source anchor, source version
---

# 配备网络工具包的 LLM 可在企业规模模拟网络中开展多阶段操作

文章介绍 Anthropic 与卡内基梅隆大学研究者开发的 Incalmo 工具包，将模型的高层攻击计划转化为具体操作，并在十个模拟网络上测试六种 LLM。研究报告，配备工具包后可完全攻陷其中五个网络、部分攻陷另外四个，而无工具包时几乎全部失败；测试覆盖25至50台主机及多阶段操作。结果提示工具增强可能降低复杂攻击门槛，也为自动化渗透测试提供研究方向。

**阅读价值：**帮助评估网络能力时区分模型自身能力与工具支撑的贡献，并为授权防御测试设计更接近企业网络的多阶段评估场景提供参考。

**证据与限制：**模拟网络没有主动防御，攻击依赖已知漏洞，部分工具专为实验场景构建；结果不代表能发现新漏洞或直接攻陷真实企业网络，防御应用收益仍待进一步验证。

[原文](https://www.anthropic.com/research/cyber-toolkits)
