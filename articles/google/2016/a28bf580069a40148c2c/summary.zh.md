---
article_id: a28bf580069a40148c2c
source_content_hash: 19457cc6473e6431cd6764674610dfe51fe30153a592b54af62bfd61b938ba76
generated_at: '2026-11-16T15:46:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 19457cc6473e6431cd67
source_anchor: our program AlphaGo achieved a 99.8% winning rate against other Go
  programs, and defeated the human European Go champion by 5 games to 0
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:56+00:00'
  source_content_hash: 19457cc6473e6431cd6764674610dfe51fe30153a592b54af62bfd61b938ba76
  reading_scope: full_text
---

# AlphaGo技术报告：用深度神经网络与树搜索掌握围棋

报告介绍AlphaGo，用值网络评估局面、策略网络选择落子，并以新搜索算法将两者与蒙特卡洛树搜索（MCTS）结合。训练流水线分三步：先用KGS服务器约3000万个专业棋手局面做监督学习训练13层SL策略网络，在保留测试集上预测专家落子准确率达57.0%（当时其他研究最优为44.4%）；再通过自我对弈的策略梯度强化学习改进出RL策略网络，对Pachi（每步10万次模拟）不搜索即取得85%胜率；最后用3000万个来自独立自我对弈对局的局面回归训练值网络，训练/测试MSE分别为0.226/0.234，单次值网络评估接近RL策略网络rollout的精度但计算量少15000倍。最终版本使用40个搜索线程、48个CPU和8个GPU，单机版在其他Go程序测试赛中胜率99.8%（494/495），分布式版（1202 CPU、176 GPU）Elo达3140。2015年10月5–9日，AlphaGo以5:0击败欧洲围棋冠军樊麾（职业二段），是计算机首次在完整围棋盘面上无让子战胜职业棋手。

**阅读价值：**了解深度强化学习与树搜索结合的经典技术方案细节：监督学习初始化、自我对弈改进、值网络避免过拟合的数据构造方法，以及APV-MCTS的异步与分布式实现；消融实验（仅值网络、仅rollout、混合λ=0.5最优）和硬件扩展性数据可为搜索与评估结合的系统设计提供参考。

**证据与限制：**结果基于围棋这一完全信息零和博弈，评估依赖内部锦标赛和BayesElo推算；对手限于当时的计算机程序和欧洲冠军樊麾，报告当时未涉及世界顶尖职业棋手；比赛条件（贴目7.5、中国规则、时间控制）由樊麾事先选定，正式赛仅五局，统计样本有限。

[原文](https://storage.googleapis.com/deepmind-media/alphago/AlphaGoNaturePaper.pdf)
