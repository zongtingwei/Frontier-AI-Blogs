---
article_id: 7e8f22d4b77904705739
source_content_hash: 8f54c23c6e070b213d6037bf7beaa28ee85483f9d7c65acb9e2874b4c861f05e
generated_at: '2026-12-16T04:24:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8f54c23c6e070b213d60
source_anchor: 'Chinese CLIP: Contrastive Vision-Language Pretraining in Chinese'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:24:09+00:00'
  source_content_hash: 8f54c23c6e070b213d6037bf7beaa28ee85483f9d7c65acb9e2874b4c861f05e
  reading_scope: full_text
---

# Chinese CLIP 技术报告：中文视觉-语言对比预训练

报告介绍 Chinese CLIP（CN-CLIP），共 5 个模型（77M 至 958M 参数，含 CN-CLIPRN50、ViT-B/16、ViT-L/14、ViT-L/14@336px、ViT-H/14），图像编码器分别用 OpenAI CLIP 或 LAION CLIP 权重初始化，文本编码器用中文 RoBERTa 初始化。预训练采用两阶段方法：Stage 1 冻结图像编码器做 LiT（locked-image tuning），Stage 2 解冻并对比微调全部参数。预训练数据约 2 亿图文对，主要来自 LAION-5B 中文子集（约 1.08 亿）和 Wukong 公开部分（约 7200 万），辅以翻译数据和约 2000 万内部数据。在 MUGE、Flickr30K-CN、COCO-CN 三个中文跨模态检索基准上，CN-CLIP 在零样本和微调设置下均超过 Wukong、R2D2 等基线，如 CN-CLIPViT-B/16 在 MUGE 零样本上 MR 达 71.1，超过 Wukong ViT-B/32 达 17.0 MR；CN-CLIPViT-H/14 在 MUGE 零样本 MR 达 78.8。在 ELEVATER ICinW 零样本图像分类的 10 个数据集上取得与 CLIP、ALIGN 具竞争力的成绩（平均 62.3）。报告还提供 TensorRT/ONNX 部署模型，视觉表征推理速度约为 PyTorch 的 1.3 至 9.5 倍，且 MUGE 零样本 MR 退化不超过 0.1。消融实验表明两阶段方法优于从头预训练；但分析也指出模型难以理解否定表达，对精细名词分类较弱。

**阅读价值：**可用于了解中文跨模态对比预训练的两阶段方法设计与数据构建细节；为构建语言特化的 CLIP 类模型提供初始化、LiT 与对比微调相结合的方案参考；部署部分给出的 TensorRT/ONNX 转换流程与推理加速、精度保持数据可直接用于工程上线决策；消融实验可帮助判断在原语种数据与翻译数据上是否使用 LiT。

**证据与限制：**评测基于 MUGE 验证集和 Flickr30K-CN、COCO-CN 测试集，COCO-CN 因预训练数据含其机器翻译版本，零样本结果存在数据泄漏可能（报告以灰底标注）；预训练数据约 2 亿样本，规模小于同期部分工作，且包含图像-文本不匹配的噪声样本；CN-CLIPRN50 明显弱于 ViT 变体，小模型蒸馏尚未解决；零样本分类依赖中文标签翻译与提示词，翻译质量影响结果（如 FGVC-Aircraft）；模型对否定语句理解差（KITTI-Distance 上将 'others' 改为 'no cars' 准确率从 49.9 降至 25.9）。以上结果为报告作者自报，非独立复现。

[原文](https://arxiv.org/pdf/2211.01335)
