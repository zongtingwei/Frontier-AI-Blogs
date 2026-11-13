---
article_id: 0d459f76f215bd181b3c
source_content_hash: 251adad9256df15b3cc096431b231dfa3af15ebc67791ac7d011b468236d06b3
generated_at: '2026-11-13T15:46:06+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 251adad9256df15b3cc0
source_anchor: DNN misclassifies 84.24% of the adversarial examples crafted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:06+00:00'
  source_content_hash: 251adad9256df15b3cc096431b231dfa3af15ebc67791ac7d011b468236d06b3
---

# 机器学习黑盒对抗攻击：替代模型、迁移性与防御评估

报告研究仅能查询分类标签、不了解目标模型结构、参数及训练数据时的黑盒对抗风险：通过少量初始输入和基于雅可比矩阵的合成数据扩充学习本地替代模型，再评估对抗样本跨模型迁移，并比较不同替代架构、扰动方式及查询成本，强调替代模型的分类准确率不等同于迁移能力。作者在自有账户创建的远程分类器上开展实验，MetaMind模型对MNIST对抗样本的误分类率为84.24%，使用手写初始样本时为78.72%；Amazon与Google模型在替代模型训练使用800次标签查询的设置下分别为96.19%和88.94%，本地交通标志分类实验的迁移误分类率为64.24%至69.03%。防御评估显示，防御性蒸馏虽能压低直接梯度攻击的效果，仍可能被替代模型迁移攻击绕过，而采用较大扰动训练的本地模型显著降低了此类攻击效果；报告据此区分梯度掩蔽与对有限扰动的实际鲁棒性，但没有证明所有防御均失效。

**阅读价值：**为分类API安全评估提供参考：应同时检查标签查询条件下的迁移风险、查询预算和扰动范围，并区分替代模型准确率、对替代模型的攻击成功率及目标模型误分类率，避免仅凭直接梯度攻击失败判断防御有效。

**证据与限制：**结果来自当时的服务、自建模型及MNIST、GTSRB图像实验，不能视为当前云服务漏洞或真实车辆攻击验证。Google上的对抗训练仅为近似实现，规范实现另在本地评估；迁移机制的梯度相关性分析提供经验解释，并非一般性理论证明。

[原文](https://arxiv.org/pdf/1602.02697)
