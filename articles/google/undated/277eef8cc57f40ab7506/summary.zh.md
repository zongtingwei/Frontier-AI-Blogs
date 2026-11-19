---
article_id: 277eef8cc57f40ab7506
source_content_hash: c8a27b9877f5c218ad293ad0eb335b92399d6cefb1144c05e7121ccac2457750
generated_at: '2026-11-19T05:32:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c8a27b9877f5c218ad29
source_anchor: "state-of-the-art convolutional networks for image classification trained\
  \ with stochastic gradient methods easily fit a ran-\n                         \
  \                             dom labeling of the training data"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:15+00:00'
  source_content_hash: c8a27b9877f5c218ad293ad0eb335b92399d6cefb1144c05e7121ccac2457750
  reading_scope: full_text
---

# 理解深度学习需要重新思考泛化：随机标签与正则化实验报告

报告通过随机化测试研究深度网络的泛化能力：在CIFAR10和ImageNet ILSVRC 2012上，将Inception、AlexNet、MLP等架构的真实标签替换为随机标签后，网络仍以随机梯度下降达到约100%训练准确率（ImageNet上Inception V3对1000类随机标签达到95.20% top-1训练准确率），甚至对打乱像素和高斯噪声输入也能完美拟合。将标签噪声比例从0逐渐增至1时，测试误差（即泛化误差）持续上升，最终趋于90%——即CIFAR10上的随机猜测水平。报告还证明显式正则化（数据增强、weight decay、dropout）既非泛化的必要条件也非充分条件：关闭ImageNet上Inception V3全部正则化器后top-1测试准确率仅从77.84%降至59.80%，远高于0.1%的随机猜测。理论上，报告构造出仅2n+d个参数的两层ReLU网络即可表达n个样本的任意标签，说明参数多于样本数时网络具备完美有限样本表达能力。报告进一步论证VC维、Rademacher复杂度和一致稳定性都无法解释这些现象，并以线性模型和核方法为例指出SGD隐式偏向最小范数解（MNIST无预处理核方法测试误差1.2%），但最小范数本身也不能预测泛化性能。

**阅读价值：**可用于理解深度学习泛化问题的经典实验设计（随机标签/像素测试）与有限样本表达能力理论构造；为讨论传统复杂度度量（VC维、Rademacher复杂度、一致稳定性）的局限提供具体论据和数值；其随机化测试方法可作为评估模型有效容量的可复用范式。

**证据与限制：**结论基于当时报告中的CIFAR10、MNIST与ImageNet ILSVRC 2012上的Inception、AlexNet、MLP等特定架构和实验设置，未做随机标签超参数调优；AlexNet开启weight decay后在随机标签上不收敛；报告指出SGD隐式正则化的分析限于线性模型与核方法，未解释不同架构间泛化差异，也未给出能解释大网络泛化的精确形式化度量。

[原文](https://arxiv.org/pdf/1611.03530)
