---
article_id: 325dc61fe35c77ed34ce
source_content_hash: 2ffc4a6cdea84da717f727eaac7c141b48e3410fab388eacaae5e05dd2d3154d
generated_at: '2026-11-16T15:49:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2ffc4a6cdea84da717f7
source_anchor: At 8 false positives per image, we detect 92.4% of the tumors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:23+00:00'
  source_content_hash: 2ffc4a6cdea84da717f727eaac7c141b48e3410fab388eacaae5e05dd2d3154d
  reading_scope: full_text
---

# 检测千兆像素病理图像中的癌症转移——技术报告

该报告提出基于CNN（Inception V3）的框架，在千兆像素H&E染色淋巴结切片中自动检测并定位乳腺癌转移肿瘤，通过滑动窗口生成肿瘤概率热图并以最大值作切片级预测。模型在Camelyon16数据集（400张切片，训练含约270张有像素级标注）上训练，采用随机采样、旋转翻转、颜色扰动和位置抖动等数据增强，用8个GPU副本以RMSProp训练。关键结果：在每张切片8个假阳性下检测92.4%的肿瘤，高于此前最佳自动方法的82.7%和一名病理医生穷举搜索的73.2%；切片级AUC在Camelyon16测试集和110张独立切片（NHO-1）上均超过97%。模型仅用3%参数（约300K）即达相近性能；ImageNet预训练、多尺度输入和颜色归一化均未带来收益。报告还发现Camelyon16训练集中两张'正常'切片（086、144）实为标注错误，并发现7张标注不完整的肿瘤切片。

**阅读价值：**可用于了解千兆像素病理图像的深度学习检测方法设计，包括处理肿瘤小块极度不平衡（中位数2%）的采样策略、非极大值抑制定位流程，以及消融实验结论（预训练/多尺度/颜色归一化的实际作用），对数字病理算法研究有直接参考价值。

**证据与限制：**结果基于Camelyon16和110张NHO-1独立切片的回顾性评测，属算法验证，未涉及临床前瞻性应用或患者结局；验证集近乎满分导致超参数无法充分调优；错误集中于失焦组织（巨噬细胞、生发中心、基质）和组织制备伪影，依赖扫描质量和标注完整性；摘要所称可降低假阴性率属研究性结论，不构成临床疗效证据。

[原文](https://arxiv.org/pdf/1703.02442)
