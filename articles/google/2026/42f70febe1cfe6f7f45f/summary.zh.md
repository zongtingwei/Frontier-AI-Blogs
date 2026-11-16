---
article_id: 42f70febe1cfe6f7f45f
source_content_hash: de5882fa16ce56cc4fb93e45113fb384b59eb632dd01156fb0c2d03838f0319a
generated_at: '2026-11-16T15:42:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: de5882fa16ce56cc4fb9
source_anchor: we used to prove key security properties of libsignal, the Signal protocol's
  reference
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:19+00:00'
  source_content_hash: de5882fa16ce56cc4fb93e45113fb384b59eb632dd01156fb0c2d03838f0319a
  reading_scope: full_text
---

# AlphaProof Code 技术报告：在机器码层面形式化验证 Signal 协议 libsignal 实现

报告介绍 AlphaProof Code，一个多智能体 AI 形式化规约与验证框架，并用它在 AArch64 机器码层面证明 Signal 协议参考实现 libsignal（v0.105.4，含 spqr v1.6.0）的关键安全性质。框架包括：人机协作的 Lean 规约编写智能体、约 7,532 行 Lean 写成的 AArch64 用户态 Linux 语义（覆盖 467 条指令、31 个系统调用）、以及自主证明智能体团队，其证明仅在 Lean 内核检查通过且与经批准的规约副本一致（由 gatekeeper 与 comparator 工具校验）后才被接受。验证对象是用官方 rustc（1.98.1）静态编译的 libsignal-cli 可执行文件，低层密码原语以契约（hook）理想化。证明约 650 万行 Lean，基于约 26,000 行可信规约与 AArch64 语义；需要人工阅读的可信部分约 18,000 行。报告在符号模型（Dolev–Yao，用 DyLean）下证明十个定理，覆盖前向保密、后攻陷安全、握手认证与 KCI 抵抗、以及量子攻击者后续破解 DH 时的握手保密；在计算模型下给出对有界经典攻击者的具体优势界（Theorem 2）。团队用 Gemini 4 Carbon 与 Claude Opus 5.5 等模型驱动的智能体，五人四周完成，作者本人未写证明代码。报告还通过重新引入两个已修复的历史 bug 并在 Lean 中证明其违反符号安全定理来检验规约强度。

**阅读价值：**可了解如何用多智能体 AI 将形式化验证成本从数十年专家工时压缩到数周，包括规约编写与审查流程、机器码语义构造、证明团队组织（40–80 个智能体运行 24–72 小时）、防止规约弱化的 gatekeeper/amendment 机制，以及符号与计算两类密码协议证明在 Lean 中的完整落地方式；Lean 开发已开源，可复用其 AArch64 语义与规约工程经验。

**证据与限制：**结果限于 libsignal-cli 的特定构建与运行环境（单线程、静态链接、固定时钟、coins 文件提供随机数、约 39 个 hook 例程与密码原语按契约信任，keygen 未验证）；密码原语安全性为假设条件而非证明；计算模型仅覆盖经典攻击者且规模受限（统计项使界在单会话约 25,000 条消息或大量长会话时失效）；符号定理不涵盖计算保密性、SPQR 后量子自愈、群聊与多设备；不建模线程、信号、动态链接等；AArch64 语义的可靠性只能通过针对 Unicorn 与 Sail 模型的测试验证而非证明；对 Signal 官方 Android/iOS 应用的适用性依赖对其他执行环境保持行为一致的信任。

[原文](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)
