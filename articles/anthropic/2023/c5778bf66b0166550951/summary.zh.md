---
article_id: c5778bf66b0166550951
source_content_hash: 1e52df98a12921c66e3145f8d4201e40767f4aee4e0b6fc4c6fa26e446e74b48
generated_at: '2026-11-13T15:38:16+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 1e52df98a12921c66e31
source_anchor: Larger models consistently generalize at a more abstract level than
  smaller models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:38:16+00:00'
  source_content_hash: 1e52df98a12921c66e3145f8d4201e40767f4aee4e0b6fc4c6fa26e446e74b48
---

# 利用影响函数研究大语言模型的训练数据归因与泛化

报告将影响函数扩展到最大520亿参数的预训练语言模型：用特征值校正的克罗内克分解曲率近似（EK-FAC）计算逆海森矩阵向量积，并比较TF-IDF候选过滤与查询批处理，后者通过低秩压缩查询梯度共享训练样本梯度的计算成本，还支持按网络层和词元分解影响。作者在小型回归、图像任务及8.1亿参数语言模型上，以近端Bregman响应函数（PBRF）为参照验证估计，发现EK-FAC准确度与LiSSA相近、优于直接梯度内积，多查询计算速度可提高数个数量级；对8.1亿、64亿、220亿和520亿参数模型的分析显示，大模型的高影响样本更体现抽象语义及跨语言关联，中间层更偏向抽象模式，220亿模型中排名前1%的序列覆盖所测查询总正影响的12%至52%。合成关系和翻译样本的顺序反转实验显示影响显著下降，角色扮演案例则支持抽象模仿训练内容的解释，但这些结果属于最终权重附近的局部归因，不能直接说明完整训练过程或排除复杂规划机制。

**阅读价值：**为追溯特定输出对应的训练样本、比较不同规模模型的泛化模式，以及定位相关层和文本片段提供方法参考；低秩查询批处理和PBRF验证设计可用于规划大模型归因实验，样本改写与顺序反转实验可帮助检验具体泛化假设。

**证据与限制：**仅分析研究用预训练模型的MLP参数，未覆盖注意力等参数、偏好微调或商业Claude模型；只搜索部分预训练语料，TF-IDF过滤还会偏向词元重叠。准确度验证中的语言模型仅为8.1亿参数，较大模型的PBRF未获同等验证；局部线性近似不能捕捉复杂电路形成等非线性训练现象，未发现直接复制也不等于排除隐蔽记忆。

[原文](https://arxiv.org/pdf/2308.03296)
