---
article_id: 13b5e4a9c5d03e32df25
source_content_hash: b8c7f9c9edbfaff621f5c92ef1156791c13fed774e679f1bc47da0be7dca4f80
generated_at: '2026-11-16T15:44:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b8c7f9c9edbfaff621f5
source_anchor: We present a novel delayed inner product algorithm for quan- tum trajectories
  which can result in an order of magnitude speedup for low noise simulation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:16+00:00'
  source_content_hash: b8c7f9c9edbfaff621f5c92ef1156791c13fed774e679f1bc47da0be7dca4f80
  reading_scope: full_text
---

# qsim 与 Cirq 近似噪声量子电路模拟技术报告

该报告介绍开源高性能态矢量模拟器 qsim 及其作为 Cirq 后端的使用方法。qsim 采用单精度运算、门融合（融合规模通常取 f=4）、SIMD 向量化（SSE/AVX2/AVX512）和 CUDA GPU 实现，运行时间随量子比特数呈指数增长，随电路深度和噪声强度近似线性增长；内存需求为 8·2^n 字节，当时云端单 GPU 最多模拟 32 量子比特、高内存虚拟机最多 40 量子比特。报告提出针对量子轨迹的延迟内积算法，利用 Kraus 算子奇异值下界推迟算子应用，在低噪声下 27 量子比特电路获得约一个数量级的加速。多节点模拟通过 Terraform 部署 HTCondor 集群在 Google Cloud Platform 上实现自动扩缩容。报告还给出基于 QCS 校准数据的近似噪声模型（衰减与退相干、并行读出错误、fSim 门相干错误、去极化错误），并在 Fermi-Hubbard 动力学、QAOA 和非相互作用费米子动力学三个实验上对比：近似噪声模型比简单去极化模型更贴近真实硬件数据。Z2 规范理论多节点示例显示当时硬件误差主导离散化理论误差。

**阅读价值：**可用于了解 qsim/Cirq 的性能优化原理（门融合、SIMD、GPU）、量子轨迹噪声模拟的加速算法，以及如何在 GCP 上搭建单机或多节点噪声模拟工作流；也可参考其按 RB/XEB 校准数据构建设备近似噪声模型的方法，用于 NISQ 算法原型验证时的噪声建模。

**证据与限制：**数值结果基于 2021 年 11 月报告时的 qsim 版本、Google Cloud Platform 机型和 QCS 设备校准数据，软硬件与云配置此后可能已变化；延迟内积加速效果依赖低噪声和 Kraus 算子结构，高噪声下优势减弱且会阻碍门融合；噪声模型为近似模型，忽略关联错误等因素，与实验对比基于特定电路实例（如 4 费米子相互作用实例、Hardware Grid 问题、13 轨道 5 电子演化），不保证对其他电路同样准确；量子轨迹的蒙特卡洛统计误差按 1/√r 缩减，需要数千条以上轨迹。

[原文](https://arxiv.org/pdf/2111.02396)
