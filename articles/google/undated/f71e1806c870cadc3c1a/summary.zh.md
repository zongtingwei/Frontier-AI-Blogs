---
article_id: f71e1806c870cadc3c1a
source_content_hash: 138b903cafd300361bc9f6436fc875ae7da270d990ca0e26013768f24e435abb
generated_at: '2026-11-16T15:47:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 138b903cafd300361bc9
source_anchor: reaching a performance of 85% of levels solved vs. a maximum of under
  60%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:20+00:00'
  source_content_hash: 138b903cafd300361bc9f6436fc875ae7da270d990ca0e26013768f24e435abb
  reading_scope: full_text
---

# Imagination-Augmented Agents（I2A）：结合模型与无模型的深度强化学习技术报告

报告提出 Imagination-Augmented Agents（I2A），一种结合 model-free 与 model-based 的强化学习架构：用学习到的环境模型向前展开多条想象轨迹（每个可能动作一条），由 rollout 编码器（LSTM）整体解读轨迹，编码结果与 model-free 路径一起输入策略网络，端到端学习如何利用不完美的模型预测，而非依赖经典规划。rollout 策略通过从 I2A 策略蒸馏获得，主体用 A3C 训练。在程序化生成关卡的 Sokoban 上，I2A（rollout 长度 5）解决约 85% 关卡，标准 model-free 基线不足 60%，加容量基线约 70%；考虑环境模型预训练（少于 1e8 帧），I2A 约在总计 3e8 帧后超过基线。rollout 长度 15 可达 90% 以上，但收益递减。用带严重伪影的低质量模型时 I2A 仍保持相近表现，而无 rollout 编码器的蒙特卡洛搜索基线在差模型下性能灾难性下降。与 MCTS 相比，达到 87% 关卡 I2A 平均仅需约 1400 次模型调用，MCTS 需约 25000 次。在 4 箱训练的 I2A 测试 7 箱时仍解过半关卡。在共享环境动力学的 MiniPacman 五个任务上，单个环境模型复用于全部任务，I2A 在所有任务上超过标准基线，稀疏奖励任务差距最大。报告介绍 I2A 每次交互比 model-free 基线慢不到一个数量级，计算量随 rollout 数量和深度线性增长。

**阅读价值：**适合研究 model-based RL 的读者了解如何让智能体学会'解读'不完美环境模型而非直接信任其预测；架构细节（rollout 编码器、蒸馏 rollout 策略、copy-model 消融、Sokoban 与 MiniPacman 实验设置和超参数）可供复现或设计类似 imagination 增强架构时参考；MCTS 对比数据可作规划效率的基准参照。

**证据与限制：**实验限于 Sokoban 和 MiniPacman 两个离散网格环境，直接在低维像素上训练，报告未在连续控制或更高维真实领域验证；环境模型需由部分预训练 agent 的轨迹数据训练，预训练帧数计入数据效率但需单独核算；I2A 推理计算开销高于 model-free 基线；I2A 加蒙特卡洛搜索提升到 95% 依赖近乎完美的模型，不适用于近似模型；'模型内模型'方法中报告假设模型与环境几乎等价，模型不完美时该组合预期失效。

[原文](https://arxiv.org/pdf/1707.06203)
