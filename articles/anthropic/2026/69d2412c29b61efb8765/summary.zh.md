---
article_id: 69d2412c29b61efb8765
source_content_hash: 1dbc756e407ca66fdd70d22fb23d002ca7f4bbd043f69ea350d2a3e416800220
generated_at: '2026-11-13T15:01:41+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 1dbc756e407ca66fdd70
source_anchor: Fast mode was 2.3× (OpenDDE) to 6.4× (Chai-1) faster than default
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:40+00:00'
  source_content_hash: 1dbc756e407ca66fdd70d22fb23d002ca7f4bbd043f69ea350d2a3e416800220
---

# Claude加速开源生物分子模型：Exact、Fast与Big推理优化报告

报告介绍内部通用研究模型Claude在两名有生物分子建模、但无推理优化或内核工程经验的科学家监督下，于不足四周内为30多个开源生物分子模型的36个实现制作优化包，沿用原权重，提供Exact（目标逐位一致）、Fast（少量精度换速度）和Big（降低显存）模式。H100基准以各未修改模型的最快正确配置为default：14个结构预测模型的Exact前向平均加速1.6×，13个模型的Fast平均4.1×；基因组学和蛋白语言模型的Exact前向加速1.2–5.0×。FlashPairformer v1在多数模型使用的pair width 128下，将三角注意力和三角乘法分别加速2.7×和1.7×。FoldBench-Lite汇总13种配置、1,925个模型—靶标对，default、Exact、Fast、Big的可接受界面比例为54.8%、55.0%、54.5%、54.2%，汇总变化均未显著偏离零。Big使单台8 GPU节点准确预测逾10,000 token体系，也能运行最高70,320残基装配体但预测不准确；单H200运行24小时的结合物设计ipSAE接近此前约100倍GPU小时的活动。

**阅读价值：**为结构预测、蛋白设计、基因组学和蛋白语言模型的推理部署提供按精度、速度与显存选型的实测参照。可结合补充材料中的模型版本、输入规模、计时口径和逐项改动复现优化，并用Big评估大体系能否装入单节点，而不将其误解为模型能力提升。

**证据与限制：**速度与显存结果限于H100及指定批量、输入规模和上游版本，Exact与Fast显存最高可增至3.2倍。部分单模型精度小幅下降不能排除；大体系结果为评分后挑选，且部分可能涉及训练数据。远超训练上下文的预测全部坍塌。结合物结果仅为ipSAE等计算评分，未经实验验证，也未分离优化模型与简化协议的作用，成本为标价估算。

[原文](https://www-cdn.anthropic.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf)
