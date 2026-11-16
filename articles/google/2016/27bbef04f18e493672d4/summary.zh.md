---
article_id: 27bbef04f18e493672d4
source_content_hash: 62c20d011633b166f7898f30916856a3d0f84672bce5aa7a00cc62d0e4078c87
generated_at: '2026-11-16T15:46:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 62c20d011633b166f789
source_anchor: and achieved a PER of 20.8% on the TIMIT test set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:27+00:00'
  source_content_hash: 62c20d011633b166f7898f30916856a3d0f84672bce5aa7a00cc62d0e4078c87
  reading_scope: full_text
---

# Neural Transducer：基于部分条件化的在线序列到序列模型（NIPS 2016 技术报告）

报告提出 Neural Transducer，一种改进的序列到序列模型：输入按固定块（block size W）到达，transducer RNN 在每块内基于编码器对该块的特征和自身跨块传递的隐状态做下一步预测，可发出零到多个符号，用 <e> 标记块结束，从而在输入逐步到达时增量产生输出而无需重算。由于发射符号的离散决策难以直接反向传播，报告用类动态规划算法近似求最优对齐来训练（对齐缓存约每100-300个序列更新一次，类似经验回放），推理用束搜索。实验上，加法玩具任务达到0%错误率；TIMIT 音素识别中，三层单向 LSTM 编码器加三层 LSTM transducer 用 LSTM 注意力取得 20.8% 音素错误率（PER），使用 Kaldi GMM-HMM 对齐时达 19.8%；三层双向 LSTM 编码器版本为 18.7%（此前序列到序列最好结果为 17.6%）。报告还发现无注意力时选好块大小（W=8）可匹配注意力版本，且跨块维持 transducer 隐状态显著降低 PER（W=15 时 34.3% 降至 20.6%），部分条件化也自然缓解了长序列上注意力丢失问题。

**阅读价值：**为需要流式输出（如实时语音识别、同声翻译场景）或超长序列转换的任务提供一种介于 CTC 与经典 seq2seq 之间的建模方案；其块级对齐的动态规划训练算法、跨块传递隐状态的消融结果和块大小与注意力机制的对比分析，可为设计在线预测模型提供参考。

**证据与限制：**主要结果基于 TIMIT 音素识别和小规模玩具任务，词汇量和任务规模有限；与已发表 seq2seq 结果（17.6%）比较时未控制正则化，作者称未做正则化方面的探索；报告未涉及真实在线翻译或大规模语音识别系统的验证。

[原文](https://proceedings.neurips.cc/paper_files/paper/2016/file/312351bff07989769097660a56395065-Paper.pdf)
