---
article_id: 6fbdf92e594301a59994
source_content_hash: 04d2908840147a94f7344380a59e80e37ba8989c22293fd2cc5c29b3c237e7da
generated_at: '2026-11-13T15:07:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 04d2908840147a94f734
source_anchor: trained using reinforcement learning on real-world coding tasks in
  a
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:54+00:00'
  source_content_hash: 04d2908840147a94f7344380a59e80e37ba8989c22293fd2cc5c29b3c237e7da
---

# GPT-5 system card 附录：GPT-5-Codex 智能体编程模型安全报告

报告介绍 GPT-5-Codex，一个在 Codex 环境中针对智能体编程优化的 GPT-5 版本，沿用 codex-1 的方法，在真实编程任务上用强化学习训练，使代码贴近人类风格与 PR 偏好、精确遵循指令并迭代运行测试直至通过。模型通过 Codex CLI、IDE 扩展、Codex web、GitHub 和 ChatGPT 移动应用提供。安全评测方面：在生产基准违禁内容评测中，GPT-5-Codex 在多数类别略低于 gpt-5-thinking（报告归因于评测噪声），但在所有基线安全评测上优于 OpenAI o3；StrongReject 越狱评测四个类别得分均在 0.992 以上。模型层面防护包括针对恶意软件开发的专门安全训练（基于合成数据管线和内部专家“黄金集”测试，Malware Refusals 得分 1，高于 codex-1 的 0.98）和基于 Instruction Hierarchy 的提示注入防护（编码任务中成功忽略注入攻击比例 0.98，与 codex-1 持平）。产品层面防护包括智能体沙箱：云端运行于默认禁网的隔离容器，本地 MacOS 用 Seatbelt、Linux 用 seccomp 与 landlock 实现隔离，默认禁网并限制文件编辑在当前工作区内；网络访问改为按项目配置允许/拒绝列表。Preparedness 评估将 GPT-5-Codex 在生物与化学领域按 High 风险处理并沿用已有防护；网络安全能力在 CTF 和 cyber range 评测中较前代显著提升，但未达 High 能力阈值。

**阅读价值：**适合安全研究者和工程团队了解智能体编程模型的风险建模与分层防护设计：模型级安全训练（恶意任务拒绝、提示注入鲁棒性）与产品级沙箱、网络访问控制的组合方案，以及各类安全评测的具体分数，可作为设计 AI 编程智能体安全策略的参考。

**证据与限制：**报告由 OpenAI 自行撰写并自报评测结果，安全分数（如 1、0.98）来自其自建评测集和内部黄金集，缺乏独立第三方验证；基准与越狱评测反映特定测试条件下的拒绝率，不代表真实使用中的安全表现；生物与化学领域沿用 GPT-5 system card 的评估与防护，原文未说明是否为 GPT-5-Codex 单独开展新的测试；官方声明不满足网络安全 High 能力阈值，属于企业自评。网络访问开启后报告明确提示存在提示注入、凭据泄露和许可证受限代码等风险，需用户自行审查输出。

[原文](https://cdn.openai.com/pdf/97cc5669-7a25-4e63-b15f-5fd5bdc4d149/gpt-5-codex-system-card.pdf)
