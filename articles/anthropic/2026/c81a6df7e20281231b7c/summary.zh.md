---
article_id: c81a6df7e20281231b7c
source_content_hash: d74b8003f3c254c35ed3b3f5940344f076c48f51347dc67a0a79022b06c31dc7
generated_at: '2026-11-13T07:02:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e07aa2bc168dae
source_anchor: reaching sub-percent agreement with the reference CLASS implementation
  across its various outputs.
validation: schema, Chinese text, exact source anchor, source version
---

# 让 Claude 持续运行以完成科学计算开发

文章以使用 Opus 4.6 开发 JAX 宇宙学玻尔兹曼求解器为例，介绍跨多日科学编程流程：明确目标、维护进度与失败记录、对照参考实现测试，并通过 Git 和持续执行循环衔接工作。作者报告，项目数日内在多项输出上达到与 CLASS 小于 1% 的差异。开发仍曾因只测试单一参数点而漏掉问题，结果也未在所有适用区间达到要求。

**阅读价值：**为有明确成功标准和参考实现的数值软件重写、迁移与调试提供流程参考，尤其强调可验证目标和跨会话保留失败经验。

**证据与限制：**属于单个开发案例与作者报告，求解器尚非生产级；最初设定的全面功能对齐和 0.1% 精度目标不能视为全部完成，也不能据此量化普遍科研提速。

[原文](https://www.anthropic.com/research/long-running-claude)
