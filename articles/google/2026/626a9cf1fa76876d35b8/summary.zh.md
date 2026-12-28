---
article_id: 626a9cf1fa76876d35b8
source_content_hash: a7510168cbb2e66a97a6e3625966f4981f8e83f1e6d21fdf3089c80810df012c
generated_at: '2026-12-28T00:35:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a7510168cbb2e66a97a6
source_anchor: we have started rolling out safeguards on our latest Gemini models
  (presently Carbon and Neon)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-28T00:35:35+00:00'
  source_content_hash: a7510168cbb2e66a97a6e3625966f4981f8e83f1e6d21fdf3089c80810df012c
  reading_scope: full_text
---

# Gemini 专用密码分析防护措施

Google DeepMind 宣布更新 Generative AI Prohibited Use Policy，明确禁止使用模型降低广泛使用的密码学安全性，并在最新 Gemini 模型（当时为 Carbon 和 Neon）上推出防护措施，阻止用于破解常用密码方案、削弱密码学困难假设或缩小影响密码学的计算复杂度类差距。此举与 NSA、CISA 和国家网络主任办公室 12 月 2 日关于加速迁移后量子加密的建议及八家 AI 实验室与互联网公司的联合承诺相关。防护措施对合法使用影响有限：防御者仍可用 Gemini 将代码移植到后量子密码、用密码库加固软件、进行安全审查和防御性安全操作；学术教育方面仍支持密码学与密码分析算法的教材学习、生成与检查数学证明（如用 AlphaProof Code 形式化验证 Signal 协议）及更广泛的数学与科学查询。官方承认双用途场景可能出现不必要的拒绝，将持续优化以降低误报，并通过 Fairwind Program 与网络防御者合作。

**阅读价值：**帮助开发者和安全研究人员了解 Gemini 在密码学相关任务上的允许与禁止边界：可继续用于后量子密码迁移、密码库加固、安全审查、密码学教学和数学证明辅助，避免触发新防护措施；也说明误报可能及反馈渠道。

**证据与限制：**防护措施仅针对 Gemini 的 Carbon 和 Neon 模型且处于逐步推出阶段，具体拦截范围和准确率未披露；官方自述对合法请求影响有限，未提供量化数据；双用途防护可能产生误拒属官方承认的已知问题。

[原文](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini)
