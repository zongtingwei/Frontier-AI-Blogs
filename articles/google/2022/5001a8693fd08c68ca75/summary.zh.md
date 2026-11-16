---
article_id: 5001a8693fd08c68ca75
source_content_hash: adbc8202552453dcd7ded0f90e1fdea731987f1a73750062b064d4c6f67e8093
generated_at: '2026-11-16T15:45:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: adbc8202552453dcd7de
source_anchor: observe an average reconstruction MSE of 0.0089 (MNIST)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:05+00:00'
  source_content_hash: adbc8202552453dcd7ded0f90e1fdea731987f1a73750062b064d4c6f67e8093
  reading_scope: full_text
---

# 用“知情攻击者”重建机器学习训练数据的技术报告

报告提出“知情攻击者”威胁模型：攻击者知道除目标点外的全部训练数据，并对已发布模型有白盒访问权。对于线性、岭回归、logistic回归等凸模型，报告给出闭式重建攻击；对神经网络，报告训练一个重建网络（RecoNN），输入被攻击模型的权重、输出目标数据点，在MNIST和CIFAR-10上成功重建高保真训练图像（1K个测试目标上平均MSE分别为0.0089和0.0049，均低于最近邻oracle基线0.0232和0.0291）。实验还系统考察影响重建成功的因素：仅使用logits的黑盒攻击性能接近白盒；不知道模型初始化参数时攻击失败；ReLU激活的模型更难攻击；未知训练轮数在约240-250轮后CIFAR-10重建出现明显失效。缓解方面，报告实验显示使用DP-GD/DP-SGD训练时，较大的ε（约100到10^6）即可有效抑制重建且测试精度几乎不降；理论上报告提出reconstruction robustness（ReRo）定义，证明RDP机制蕴含ReRo，且ε=o(d)级别的DP即可在高维、先验不确定性大的场景下阻止重建。

**阅读价值：**模型开发者可用RecoNN类攻击评估已发布模型对单条训练数据点记忆和重建风险；报告的ReRo与DP关系分析可用于选取足够的差分隐私参数（表明远大于成员推理防护所需的ε也可能足以防重建）；附录中关于初始化随机性、激活函数、训练轮数等因素的实验可指导训练流程设计以降低记忆。

**证据与限制：**威胁模型极端：攻击者已知除目标点外全部训练数据，攻击成本高（每个目标需训练一个shadow模型，CIFAR-10的RecoNN达226M参数），报告也指出实际攻击者难以直接利用该威胁模型；实验限于MNIST/CIFAR-10上最多100K参数的小模型，扩展到更大模型未验证；无随机初始化时失败这一结论只是基于成员推理任务的间接证据；DP缓解依赖先验不确定性等条件假设，报告建议需在具体应用中验证。

[原文](https://arxiv.org/pdf/2201.04845)
