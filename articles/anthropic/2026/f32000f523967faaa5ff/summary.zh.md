---
article_id: f32000f523967faaa5ff
source_content_hash: 221997b4266b39715509876480bd686bd9c8fb2b338fb92e54c3b05bee953e0f
generated_at: '2026-11-21T03:36:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 221997b4266b39715509
source_anchor: no possible input to a given binary results in a crash
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:36:37+00:00'
  source_content_hash: 221997b4266b39715509876480bd686bd9c8fb2b338fb92e54c3b05bee953e0f
  reading_scope: full_text
---

# 附录报告：LLM 使大规模形式化软件验证成为可能

报告描述用 Claude 对 OSS-Fuzz 入口点生成机器级形式化证明的技术细节。证明对象是运行于 Linux 的 RISC-V 编译二进制，基于 RISC-V 与 Linux 进程的形式语义直接解释二进制，避免了源码翻译可能引入的误差。完整定理包含三部分：ASan 插桩二进制对所有不超过 64 MiB 的输入无故障、中止或未建模行为；插桩版与普通版在读写事件、退出方式与文件系统终态上等价；普通版二进制同样无崩溃。在 Python 解释器实验中，Claude 用带形式化契约的 Verus（配 Z3 求解器）在安全 Rust 中实现并验证了基于 λπ 语义的 17 层解释器，形式语义与 CPython 的一致性通过运行 170 万余个（多为随机）Python 程序以实证方式建立；注入的七个 bug 中五个逃过随机测试，但全部被证明捕获。Claude 共写出约十亿行 Rocq 证明，其中约 1.8 亿行通过证明检查器；单个成品证明约 60 万行 Rocq、约 1400 个文件，一半以上由自写工具机器生成，检查一次需 30 分钟至数小时 CPU 时间。专家评审指出 agent 证明冗长、缺乏抽象，能否扩展到更复杂程序仍是未解决的问题。

**阅读价值：**了解用 LLM 生成二进制级形式化证明的具体方法（定理分解、等价性定义、Verus/Rocq 工具链、证明规模与检查成本），以及 agent 证明风格与人类专家的差异和规模化瓶颈，可用于评估 LLM 辅助形式化验证的可行性。

**证据与限制：**所有结果为报告方自述：解释器语义与 CPython 的一致性仅是实证检验而非形式化保证；OSS-Fuzz 证明仅覆盖 fuzz driver 实际执行的约 20–50% 代码；比较用任务为缩小版（283–2,491 指令、mini-ASan），与真实环境不同；agent 冗长证明风格能否扩展尚无定论。

[原文](https://assets.claude.com/044c0e76168185e89a7d069ac71a55db70e2dc10.pdf)
