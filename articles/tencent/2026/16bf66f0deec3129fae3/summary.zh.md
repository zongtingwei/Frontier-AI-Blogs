---
article_id: 16bf66f0deec3129fae3
source_content_hash: 287534936a834f0d6fd94597f0ae598453d6f108f5df3cc0b42a09a3c7de4804
generated_at: '2026-12-16T04:23:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 287534936a834f0d6fd9
source_anchor: a larger-batch configuration reduces time-to-target only when its throughput
  gain exceeds its samples-to-target penalty
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:29+00:00'
  source_content_hash: 287534936a834f0d6fd94597f0ae598453d6f108f5df3cc0b42a09a3c7de4804
  reading_scope: full_text
---

# Tencent Hunyuan报告：LLM强化学习中大批量何时有益

报告研究固定硬件下增大batch能否缩短LLM强化学习的达到目标时间（time-to-target），将问题分解为算法侧（每样本学习效率）与系统侧（吞吐率）两层。核心决策规则为：仅当吞吐增益超过样本惩罚（samples-to-target penalty）时，大批量才降低time-to-target。算法侧实验用GRPO训练Qwen3-30B-A3B-Instruct-2507（数据来自DAPO-MATH-17K，评测AIME 2024/2025 mean@32），并用PPO训练内部Hunyuan 3B激活参数混合专家模型。Adam采用平方根学习率缩放后，GRPO在P=64–1024、PPO在B=256–2048范围内学习曲线按累计样本近似对齐（batch-size不变性），超出范围（如P=2048/4096、B=4096）则偏离；固定学习率对照组破坏对齐，batch翻倍使samples-to-target增加67%。系统侧利用生成与训练的不对称性：自回归解码在低并发时受内存带宽限制，增大rollout批量使PPO生成吞吐提升2.29×、GRPO提升1.36×，而训练时间近似随batch线性增长。GRPO中调过学习率的大批量配置将time-to-target最多降低29%（P=1024时归一化至0.71），固定学习率的P=256对照反而比基准慢1.42×。报告给出'先对齐再加速'的两阶段调参流程：先用平方根规则初始化学习率并估计样本惩罚，再增大生成并发直至吞吐平台，最终选最大化q/r_N的配置。

**阅读价值：**为在固定硬件上做LLM RL训练调参的工程团队提供可操作的batch选择规则与两阶段调参算法；提示更换batch必须重调学习率，并可用梯度范数随batch的-1/2缩放作为噪声主导区间的诊断信号。

**证据与限制：**实验仅重调学习率，未探索其他batch相关超参数；不变性范围有界且依赖具体模型、任务、奖励与硬件设置；PPO的actor与critic临界batch可能不同，报告未给出critic的临界batch分析；GRPO组大小仅测试G∈{8,16}；系统侧吞吐数值为特定硬件与部署配置下的测量，需按目标环境重新剖析；附录Roofline数值为分析性下界而非端到端测量。

[原文](https://arxiv.org/pdf/2608.29296)
