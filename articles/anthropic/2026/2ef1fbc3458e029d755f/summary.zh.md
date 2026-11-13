---
article_id: 2ef1fbc3458e029d755f
source_content_hash: 190972dfa3a80cc8b30257f66e57f5d556dd6f4059224c1d440d8625e488fe56
generated_at: '2026-11-13T08:19:02+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c96a2b61c76707
source_anchor: These attack chains demonstrate the model’s ability to create sophisticated,
  multi-step exploits
validation: schema, Chinese text, exact source anchor, source version
---

# 利用 Claude 发现并验证关键现实软件中的漏洞

Anthropic 报告使用未发布的内部研究模型，在初始提示后构建涉及 Chrome、Safari、Android、Windows 和 Linux 的五类攻击链，展示代码执行、数据访问、锁屏绕过及拒绝服务等影响。文章称相关问题已向厂商协调披露并修复，同时总结大规模并行扫描、多样化策略和统一验证流程的经验，建议将安全扫描前移至代码变更阶段。

**阅读价值：**为防御团队评估模型辅助漏洞研究提供案例，并为扫描覆盖、发现验证和开发流程中的安全检查提供参考。

**证据与限制：**结果来自厂商选择性披露的案例及概念验证，未给出整体成功率、计算成本或独立复现统计；不能据此认定公开 Claude 模型具备相同能力。

[原文](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)
