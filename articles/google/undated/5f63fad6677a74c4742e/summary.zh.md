---
article_id: 5f63fad6677a74c4742e
source_content_hash: 2a22b892d14c4118ff31c38a8880ed9be446ef5c6676a738bc3de912029531cf
generated_at: '2026-11-16T15:49:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2a22b892d14c4118ff31
source_anchor: a stream of over 100 visual classification tasks, sorted chronologically
  and extracted from papers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:00+00:00'
  source_content_hash: 2a22b892d14c4118ff31c38a8880ed9be446ef5c6676a738bc3de912029531cf
  reading_scope: full_text
---

# Nevis'22 技术报告：源自30年计算机视觉研究的100任务持续学习基准

报告介绍了 Nevis'22（Never-Ending VIsual-classification Stream）基准，由 DeepMind 团队构建。流构造方法为：从 BMVC、ECCV、CVPR、ICCV 等主要计算机视觉会议 1992 至 2021 年的论文中每年均匀随机抽取约90篇，人工提取其中的分类任务，只保留使用公开、非废弃、许可允许数据集的任务，并去除10年窗口内的重复数据集，最终得到按发表时间排序的106个图像分类任务，共约800万张图像，数据集规模跨四个数量级，覆盖 OCR、物体、纹理、场景、人脸、卫星、医学等十类领域。评测将流分为前27年79个任务的 meta-train 流和最后3年27个任务的 meta-test 流，禁止访问未来任务，以 meta-test 平均错误率与全流累计 FLOPs 的 Pareto 前沿作为指标，超参搜索的计算成本也计入。基线包括独立训练（Indep）、顺序微调（FT，含按最近任务或 k 近邻估计任务相关性选源）、多任务（MT）、预训练（PT，ImageNet 监督预训练及 ALIGN/LTIP 上 CLIP 预训练的 PT-ext）、PT+FT 及贝叶斯超参优化（BHPO）。主要结果：所有迁移方法均优于 Indep，基于动态任务相关性估计的 FT-d 表现最好，与最差方法差距约5%绝对错误率；预训练模型再叠加流内微调（PT-ext + FT-d）进一步降低错误率；MT 因重新学习表示的计算成本不划算；BHPO 未改善 Pareto 前沿。消融显示所有方法对 OCR 与末尾医学/新冠X光新领域迁移不佳，也无法从小数据集聚合知识迁移到大任务；移除 ImageNet 使 FT-d 在 meta-test 错误率上升3%。

**阅读价值：**可用于了解持续学习、元学习与 AutoML 交叉方向的大规模评测设计：报告给出可复现的流构造流程、训练与评测协议（Algorithm 1）、开源代码（github.com/deepmind/dm_nevis）及计算受限用户可用的24任务 short 流和更低预算的实验配置，同时提供了顺序微调链、迁移矩阵、任务顺序、集成等详细消融，可指导方法选择与基准实现。

**证据与限制：**结果基于报告自建的基线实现，图像统一缩放至64×64，该预处理对细节敏感任务（如人群计数）明显次优；仅限监督分类单一模态，不代表多模态或强化学习场景；基线未涵盖专门的持续学习方法，且部分结论（如 FT-d 优于 MT）依赖于特定计算预算与随机种子设置；报告中的错误率与 FLOPs 数字仅反映其 2022 年实验条件。

[原文](https://arxiv.org/pdf/2211.11747)
