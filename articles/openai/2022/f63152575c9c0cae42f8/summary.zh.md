---
article_id: f63152575c9c0cae42f8
source_content_hash: f699470f140801934d2dc2603ae918af9b5120587d2ee2faf23c9380b75f0018
generated_at: '2026-11-13T15:42:27+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: f699470f140801934d2d
source_anchor: Fine-tuning the diff model on accepted diffs from an initial series
  of runs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:27+00:00'
  source_content_hash: f699470f140801934d2dc2603ae918af9b5120587d2ee2faf23c9380b75f0018
---

# ELM：以大语言模型驱动程序进化与条件化设计

报告提出ELM，将代码语言模型作为遗传编程的变异算子：由三亿参数的diff模型修改Python程序，结合MAP-Elites按机器人高度、宽度和质量保存多样化优胜解，再用搜索中获接纳的修改微调变异模型，提升有效修改比例、可执行程序比例与质量多样性得分。实验在二维Sodarace物理仿真中，从四种人工种子程序分别开展三次独立搜索，每次评估102.4万个候选；排除下游适应较差的径向种子结果后，按各生态位最佳表现的50%或80%筛选，形成28万与9.5万条程序数据，训练出的语言模型能生成质量与多样性接近数据集样本的设计，但模型超过8500万参数后未呈现明确的持续收益。最后，报告通过离散地形编码或ResNet50图像编码加入条件输入，以带KL约束的PPO训练模型针对不同地形生成机器人，多数情况下性能接近或超过从数据集或预训练模型抽取1024个候选所得的最佳结果；不过训练存在发散，连续变化的隧道高度实验仍收敛到固定设计，尚未证明稳健的环境插值或持续开放式创新。

**阅读价值：**为缺少领域样本的程序生成任务提供“进化搜索生成数据—语言模型学习—条件强化学习”的研究参考，并展示如何分别评价程序有效性、解的质量与多样性，以及下游环境适应能力。

**证据与限制：**证据来自简化物理仿真，不能直接推及实体机器人。训练集与常规测试集取自同批搜索运行，主要分布外补全测试仅涉及三个程序且报告1024次采样中的最佳表现；强化学习统计排除了少量发散运行。种子选择影响下游适应，高质量多样性得分不保证泛化，报告未实现真正的开放式演化。

[原文](https://arxiv.org/pdf/2206.08896)
