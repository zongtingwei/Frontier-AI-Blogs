---
article_id: 5f1afd967230e0ec36eb
source_content_hash: d1f5a1321972f713721e184846f9516695fd543bdf7678abd8ce188c720c1203
generated_at: '2026-11-16T15:48:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d1f5a1321972f713721e
source_anchor: 'developed a search algorithm that found a

  procedure to multiply two 4 × 4 complex-valued matrices using 48 scalar multiplications'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:58+00:00'
  source_content_hash: d1f5a1321972f713721e184846f9516695fd543bdf7678abd8ce188c720c1203
  reading_scope: full_text
---

# AlphaEvolve 技术报告：基于演化式 LLM 编程智能体的科学与算法发现

报告介绍 AlphaEvolve，一个结合前沿 LLM（Gemini 2.0 Flash 与 Pro 混合调用）与演化计算的编程智能体：用户以 EVOLVE-BLOCK 标注待演化代码并提供自动评估函数，系统通过提示采样、LLM 生成 diff、执行评估、程序数据库（MAP elites 与岛屿模型启发）组成的异步演化循环迭代改进算法。在数学与算法发现方面，报告称其改进 14 个矩阵乘法张量分解目标的最优秩，包括用 48 次标量乘法实现 4×4 复数矩阵相乘（56 年来首次改进 Strassen 1969 的 49 次算法）；在 50 余个开放数学问题中约 75% 重现最佳已知构造、约 20% 发现可验证更优的构造，如 11 维 kissing number 下界由 592 提升至 593，并改进 Erdős 最小重叠问题等界。工程方面，报告介绍四项应用：Borg 数据中心调度启发式平均持续回收约 0.7% 的车队计算资源、Gemini 训练用矩阵乘法 kernel 的 tiling 启发式带来平均 23% kernel 加速与约 1% 训练时间缩短、TPU 算术电路 Verilog 简化（删除冗余位）、以及直接优化 XLA 生成的 FlashAttention 中间表示，kernel 提速 32%、前后处理提速 15%。消融实验显示演化机制、上下文提示、全文件演化、meta prompt 与强 LLM 各组件均对结果有显著贡献。

**阅读价值：**适合想复现或借鉴 LLM 演化式代码搜索的读者：报告给出任务 API（evaluate 函数与演化块标注）、diff 输出格式、评估级联/LLM 反馈/并行评估机制与消融结论，可用于设计自动算法改进流程；数学结果附有 Google Colab 中的构造与验证代码，可直接核验矩阵分解与几何构造。

**证据与限制：**报告说明该方法仅适用于能设计自动评估器的问题，依赖人工实验的领域超出范围；工程收益数据为 Google 自报，调度与 kernel 加速基于其特定基础设施与负载，未必可迁移；14 个矩阵乘法目标中有 2 个（如 ⟨4,4,9⟩、⟨6,6,6⟩）未达最优，更大矩阵规模遇到内存限制；数学构造多为对已知界的微小改进，且部分界（如不确定性不等式常数）随后被更精细方法进一步超越；kernel 加速与训练时间缩短为官方测量值，未含独立第三方验证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/AlphaEvolve.pdf)
