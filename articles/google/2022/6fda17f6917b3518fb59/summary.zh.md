---
article_id: 6fda17f6917b3518fb59
source_content_hash: 73b06979c85e8c0a487f2ff6e5f2505eb482331e5c3f34666e54765f38530318
generated_at: '2026-11-16T11:28:01+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 73b06979c85e8c0a487f
source_anchor: We feed measurements from our Sycamore processors, such as qubit decay,
  dephasing, gate and readout errors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:59+00:00'
  source_content_hash: 73b06979c85e8c0a487f2ff6e5f2505eb482331e5c3f34666e54765f38530318
  reading_scope: full_text
---

# Quantum Virtual Machine：利用处理器实测误差模拟量子电路

博客介绍当时免费提供的 Quantum Virtual Machine，将 Sycamore 处理器实测的量子比特衰减、退相干、门与读出误差结合设备连接关系，模拟接近真实处理器的输出。当时支持 Weber 和 Rainbow，可从 Colab 部署并用 Cirq 1.0 编程，无须等待硬件队列；超出 Colab 模拟规模的任务可借助额外高性能计算资源扩展。

**阅读价值：**为近期量子硬件的电路原型开发、测试与优化，以及量子编程课程设计提供模拟工具参考，便于在接触真实设备前反复迭代。

**证据与限制：**QVM 输出来自结合硬件测量的模型模拟，并非直接运行真实量子处理器；文章链接了实机对比材料，但未给出误差指标或加速数据，模拟规模仍受计算资源限制。

[原文](https://blog.google/innovation-and-ai/technology/research/our-new-quantum-virtual-machine-will-accelerate-research-and-help-people-learn-quantum-computing)
