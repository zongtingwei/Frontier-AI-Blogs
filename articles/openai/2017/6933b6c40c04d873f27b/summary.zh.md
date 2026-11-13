---
article_id: 6933b6c40c04d873f27b
source_content_hash: f2bc868fe158edfd434d4bcc95a1ba40ad99148b5b155223a5e25723e3bd1f86
generated_at: '2026-11-13T14:57:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f2bc868fe158edfd434d
source_anchor: We find that a large fraction of adversarial examples are classified
  incorrectly even when perceived through the camera.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:32+00:00'
  source_content_hash: f2bc868fe158edfd434d4bcc95a1ba40ad99148b5b155223a5e25723e3bd1f86
---

# 物理世界中的对抗样本：ICLR 2017 工作坊技术报告

该报告由 Alexey Kurakin、Ian Goodfellow 和 Samy Bengio 撰写，首次系统验证对抗样本在物理场景中依然有效。作者在预训练的 ImageNet Inception v3 分类器上比较三种对抗样本生成方法：单步的 fast 方法、报告提出的基本迭代法（每次步长 α=1，迭代次数取 min(ε+4, 1.25ε)）以及迭代最小似然类别法（将图像推向网络预测概率最低的类别）。在 50,000 张 ImageNet 验证图像上的对比显示，fast 方法在较小 ε 下即把 top-1 准确率降低约一半，迭代方法利用更细微的扰动，最小似然类别法在较小 ε 时就能破坏大多数图像的正确分类。物理实验将干净与对抗图像打印（Ricoh MP C5503 打印机，600dpi），用 Nexus 5x 手机相机拍摄并借助二维码自动裁剪后重新分类。结果表明相当比例的对抗样本经拍摄后仍被误分类：平均情形下 fast 方法 ε=16 时约 2/3 图像被 top-1 误分类、约 1/3 被 top-5 误分类；预筛选情形（只保留原始数字图像上 confidently 误分类的样本）中迭代最小似然类别法 ε=2 时照片 top-1 误分类率达 93.1%。作者还发现 fast 方法生成的对抗样本对照片变换最稳健，迭代方法更易被破坏；且攻击无需针对相机做任何修改。附加实验考察亮度、对比度、高斯模糊、高斯噪声和 JPEG 编码五种人工变换，亮度与对比度变化破坏率低于 5%（fast 与基本迭代法），而模糊、噪声和 JPEG 编码对迭代方法的破坏率可达 80%–90%，但没有任何变换能破坏全部对抗样本。报告还展示了黑盒攻击演示：打印的对抗图像使与生成模型不同的 TensorFlow 相机演示应用误分类。

**阅读价值：**可用于理解物理对抗样本攻击的可行性证据与实验设计范式，包括破坏率的定义、平均情形与预筛选情形两种威胁模型的区分，以及不同攻击方法在鲁棒性与攻击强度上的权衡；其中的迭代攻击方法（basic iterative、least likely class）是后续对抗鲁棒性研究的常用基线。

**证据与限制：**实验假设攻击者完全掌握模型架构与参数（白盒），黑盒场景仅依赖迁移性做了简单演示而未做系统实验；照片均在正常室内光照、相机大致正对纸面条件下拍摄，未测试极端角度或光照；结果基于单一 Inception v3 模型和纸质打印图像，未显式建模相机变换，报告明确指出所得成功率只是更专门化攻击的下界。

[原文](https://arxiv.org/pdf/1607.02533)
