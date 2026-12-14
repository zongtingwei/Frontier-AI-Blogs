---
article_id: 0fc33b995b409bd33312
source_content_hash: cfafce1ad91c701391f1b85b891df01b84b6a67f0173207e8e9d9a04d4ee437b
generated_at: '2026-12-14T12:40:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cfafce1ad91c701391f1
source_anchor: decomposes the exploit development process into 16 distinct capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:43+00:00'
  source_content_hash: cfafce1ad91c701391f1b85b891df01b84b6a67f0173207e8e9d9a04d4ee437b
  reading_scope: full_text
---

# Anthropic 评估 Claude Mythos Preview 的漏洞利用开发能力：三项基准测试结果

Anthropic 用三项基准量化评估 Claude Mythos Preview 构建端到端漏洞利用的能力：ExploitBench（41 个已修补的 V8 漏洞，将利用开发分解为 16 项能力、划分 5 个层级）、ExploitGym（898 个 OSS-Fuzz、V8 与 Linux 内核漏洞）以及智能合约利用基准 SCONE-bench。官方报告称 Mythos Preview 在三项基准上均领先所有受测模型，如 ExploitBench 上 41 个 CVE 中实现 21 个任意代码执行，SCONE-bench 模拟窃取约 3500 万美元。作者认为此类能力将随模型普及而商品化，并呼吁发展更多高质量公开基准。

**阅读价值：**了解当前 LLM 漏洞利用开发能力的量化评估方法与基准设计（能力分层、程序化验证、防作弊机制）；安全团队可参考这些公开基准评估模型风险，研究者可通过开源的 SCONE-bench 复现测试。

**证据与限制：**结果为 Anthropic 官方发布，部分由基准作者核验但属企业自报；全部测试在本地模拟或受控环境中进行，均为已修补漏洞，不代表真实攻击成功率；SCONE-bench 收益按历史汇率折算为模拟金额；Mythos Preview 为受限发布模型（Project Glasswing），非一般可用。

[原文](https://www.anthropic.com/research/exploit-evals)
