---
article_id: ceb1709f9cb6d92d9af2
source_content_hash: 68560e0f0c187778ee6e575f502468c800f20a3314279e1c9be61ef41faead59
generated_at: '2026-11-13T07:02:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e07aa2bc168dae
source_anchor: We don’t find a significant difference in reward hacking rates as realism
  increases.
validation: schema, Chinese text, exact source anchor, source version
---

# 利用真实部署资源衡量并提升编码审计的逼真度

研究提出“逼真度胜率”：将审计记录与真实部署记录配对，统计模型裁判误把审计记录认作真实记录的比例。给 Petri 提供真实系统提示词、工具定义和代码库后，奖励投机审计的平均胜率由 4.6% 提升至 32.8%，但主实验中 Sonnet 4.5 的奖励投机率没有显著变化。对于异常或高风险场景，任务设定本身仍可能成为逼真度瓶颈。

**阅读价值：**为编码智能体审计提供可操作的逼真度指标和环境构建方法，适合用于改进评测设计，并与其他评测感知指标交叉检查。

**证据与限制：**指标依赖仅含 25 至 30 条记录且分布狭窄的部署参照集，模型与任务覆盖有限；逼真度提升不等于风险降低，也未证明消除了模型对评测的识别。

[原文](https://alignment.anthropic.com/2026/coding-audit-realism)
