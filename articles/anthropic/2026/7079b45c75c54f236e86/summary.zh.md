---
article_id: 7079b45c75c54f236e86
source_content_hash: 7e5ef088ccb4c8f69e2d88f45e52a4b4cc488cb88c29e9e81466011c1cf9a7e2
generated_at: '2026-12-13T13:20:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7e5ef088ccb4c8f69e2d
source_anchor: In seven of the eight tasks, the discovered circuits significantly
  reduce both Toffoli
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:20:45+00:00'
  source_content_hash: 7e5ef088ccb4c8f69e2d88f45e52a4b4cc488cb88c29e9e81466011c1cf9a7e2
  reading_scope: full_text
---

# 用大语言模型进化搜索发现更优可逆量子线路的技术报告

报告提出一种进化搜索框架：LLM（使用 OpenEvolve 与 Claude Mythos 5）在高层 Python 接口上提出候选线路设计，独立评估器在 kickmix 线路模型下以计算基轨迹模拟验证正确性，并按 Toffoli 数×峰值量子比特数的 TQ 代价打分。搜索覆盖数值计算、化学、优化、量子模拟和数论等八个编译任务，反复出现三项设计原则：条件路由代替受控算术、从寄存器状态解码分支历史而非存储完整历史、利用允许的失败预算排除罕见昂贵输入。八个任务中七个的发现线路在 Toffoli 数和比特数上同时优于基线，例如 Reed–Solomon DQI 解码器从 5.1×10^6 Toffolis 降至 4.4×10^5（TQ 改进 12 倍），HHL 旋转角任务 TQ 改进 32 倍；第八个任务发现了基于 divsteps 的素域模逆新可逆架构，完整基准线路用 4.0×10^6 Toffolis 和 935 比特。

**阅读价值：**可了解如何用评估器引导的 LLM 搜索超越固定线路的局部优化、发现新可逆算法结构；报告详述的正确性测试框架（采样轨迹的统计保证、式(20)-(21)）、TQ 代价模型、MAP-Elites 保留多权衡解的机制，以及条件路由、分支解码、失败预算三条原则，可直接作为可逆量子算术线路设计与自动化线路搜索的方法参考。

**证据与限制：**结果为逻辑层面的 Toffoli 与比特数估计，属理论编译与模拟验证，未在真实量子硬件上执行；评估器对大输入域采用采样测试而非穷尽验证；搜索受任务接口、固定计算基编码和 TQ 目标函数约束，coset 表示等改变编码的优化不在框架内；多个线路允许约 10^-4 至 10^-6 量级的失败概率，依赖特定输入分布；报告作者包含 Anthropic 相关人员并使用 Anthropic 模型，资源比较依赖所选基线参数调优。

[原文](https://arxiv.org/pdf/2610.22367)
