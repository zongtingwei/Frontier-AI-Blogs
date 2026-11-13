---
article_id: 9234b3d489e90dac0d0d
source_content_hash: 18933caa4ce97e88334fc45d0bd9f7ff2682d40f3e46467392e2e17ed968bae9
generated_at: '2026-11-13T15:00:57+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 18933caa4ce97e88334f
source_anchor: Claude built the full interpreter, with all 17 tiers, and proved
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:00:57+00:00'
  source_content_hash: 18933caa4ce97e88334fc45d0bd9f7ff2682d40f3e46467392e2e17ed968bae9
---

# LLM 形式化软件验证报告附录：证明范围、规模与评测设置

报告附录解释了三类验证工作。OSS-Fuzz 证明直接解释 RISC-V Linux 二进制，要求对所有小于 64 MiB 的输入及所有内存布局，ASan 版与普通版均不发生故障、中止或未建模行为，并产生相同读写事件、退出方式和文件系统状态。Python 解释器实验中，Claude 用 safe Rust 完成全部 17 层实现，以 Verus 和 Z3 证明其符合基于 λπ 的形式语义；该语义与 CPython 的一致性仅通过逾 170 万个多为随机的程序作经验检验。注入早期版本的七个缺陷中，五个逃过随机测试，七个均使证明失败。OSS-Fuzz 项目共生成约十亿行 Rocq 证明，其中约 1.8 亿行进入通过检查器的证明；单个完成证明约 60 万行、1400 个文件，检查耗时 30 分钟至数小时。比较模型所用的 36 项任务则缩小真实入口，将输入限为 64 字节，以约 100 条指令的 mini-ASan 替代真实运行时，程序规模为 283–2491 条指令。

**阅读价值：**可用于判断这些证明实际保证的二进制行为范围，复现解释器与缩略任务的设计，并估算证明生成、检查和后续维护的规模成本。

**证据与限制：**程序等价不涵盖性能，也无法区分不同崩溃原因或一方崩溃、另一方静默死循环；形式语义与 CPython 的对应没有形式化证明。证明仍冗长且复用不足，能否扩展到更复杂程序尚不确定；36 项缩小任务不能直接代表完整 OSS-Fuzz 难度。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/6867eadf760258fa8b42a504600cd3c036d16358.pdf)
