---
article_id: e4ccd46451d8f5ccd063
source_content_hash: 15dc963ef51b84d42fd9116ca11c72d6d1efa852331f2f23a45e9aa000c6e662
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: By collecting hundreds of thousands of examples of neurons interacting
  and visualizing those
validation: schema, Chinese text, exact source anchor, source version
---

# 介绍激活图谱：可视化神经网络的联合表征

文章介绍 OpenAI 与 Google 研究者合作开发的激活图谱，通过汇集大量神经元交互实例，把特征可视化从单个神经元扩展到共同表征的空间。研究者借此发现图像分类中的虚假相关性：模型把面条作为判断炒锅的线索，在图像角落加入面条可使其在所述实验中有45%的概率误判，展示了可解释性工具帮助定位模型弱点的潜力。

**阅读价值：**为视觉模型审计提供具体思路：先观察联合特征，再提出可检验的错误机制，并用图像修改验证模型是否依赖无关线索。

**证据与限制：**结果来自文中视觉模型及特定攻击实验，不能把攻击成功率推广到其他模型；与公平性问题的相似性属于结构类比，并非已验证的偏见检测能力。

[原文](https://openai.com/index/introducing-activation-atlases)
