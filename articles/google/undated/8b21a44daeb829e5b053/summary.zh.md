---
article_id: 8b21a44daeb829e5b053
source_content_hash: 18a84400dec65ed1839c399702254e688e1606c65b8c3ac4fc762e94601bebd8
generated_at: '2026-11-16T15:48:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 18a84400dec65ed1839c
source_anchor: Sparse Access Memory (SAM), that retains the representational power
  of the original approaches whilst training efficiently with very large memories
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:13+00:00'
  source_content_hash: 18a84400dec65ed1839c399702254e688e1606c65b8c3ac4fc762e94601bebd8
  reading_scope: full_text
---

# SAM：用稀疏读写扩展记忆增强神经网络的技术报告

报告提出Sparse Access Memory（SAM），一种记忆增强神经网络（MANN）架构，将NTM式的外部记忆读写限制为稀疏子集：读取仅保留K个（通常4或8）最大权重的位置，借助近似最近邻索引（FLANN随机k-d树或LSH）在O(log N)时间内完成内容寻址；写入仅作用于此前读取位置或最久未访问的槽位，并只缓存每步稀疏修改、在反向传播时回滚记忆，从而实现每步O(1)空间和O(log N)时间。控制器为单层LSTM。基准测试中，100万记忆槽时SAM比NTM快1000倍以上（k-d树1600倍），64K槽时NTM耗29 GiB而SAM仅7.8 MiB。学习方面，SAM在NTM三个算法任务（复制、关联回忆、优先排序）上与稠密模型数据效率相当，部分任务更优；经指数课程训练可在数百万槽记忆上进行超过4000步的BPTT，并在训练至长度10000后泛化到200000长度的关联回忆序列。Omniglot一次性识别中SAM以更大记忆优于其他模型（100字符下错误<0.2）。报告还给出稀疏版DNC（SDNC），在2000槽时比DNC快约440倍、省约240倍内存，且在Babi 20个任务中以无监督记忆访问解决了除1个外的全部任务，为当时最优报告结果（最佳运行平均误差2.9%）。

**阅读价值：**了解如何用稀疏访问和高效数据结构（ANN索引、CSR稀疏格式、环形链表）使可微外部记忆扩展到数十万槽和数千时间步；可作为设计可扩展记忆架构或复现SAM/SDNC基准的参考，报告附录提供复杂度证明、训练超参数与Babi完整结果表。

**证据与限制：**实验以合成算法任务、Babi玩具问答和Omniglot一次性分类为主，未涉及语言建模或机器翻译等实际应用；SDNC的时间关联矩阵未传梯度，且评测基于2016年硬件与Torch7实现；SDNC在Babi的最佳结果来自15次运行中按验证集挑选的最佳运行，方差较大。

[原文](https://arxiv.org/pdf/1610.09027)
