---
article_id: c129e904a22d86f9e0a4
source_content_hash: c6d5251fae1f27ffeaf3d346e25ee79ac01ff4a7503d5648e87f90d17957dcf1
generated_at: '2026-11-13T15:38:47+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c6d5251fae1f27ffeaf3
source_anchor: In all distillation experiments, we initialized the consistency model
  with pre-trained EDM weights.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:38:47+00:00'
  source_content_hash: c6d5251fae1f27ffeaf3d346e25ee79ac01ff4a7503d5648e87f90d17957dcf1
---

# 一致性模型：单步图像生成、扩散蒸馏与零样本编辑

报告提出一致性模型，将概率流常微分方程同一轨迹上不同噪声水平的点映射至共同起点，通过边界条件避免恒定输出的退化解，实现单次网络前向生成，并可交替去噪与注入噪声，以增加计算量改善样本质量。训练分为利用预训练扩散模型和数值求解器构造相邻点的一致性蒸馏，以及对同一真实样本施加共享高斯噪声、无需预训练教师的一致性训练；目标网络采用指数移动平均与停止梯度稳定优化，消融实验支持蒸馏使用感知距离LPIPS与Heun求解器，独立训练则逐步增加离散步数并调整平均系数。报告在CIFAR-10、64×64 ImageNet及256×256 LSUN上以FID等指标评估，蒸馏模型单步FID分别在前两者达到3.55和6.20，两步降至2.93和4.70，独立训练在CIFAR-10的单步FID为8.70；卧室模型还展示无需任务专门训练的补全、着色、超分辨率与笔画引导编辑，但这些结果不代表全面超过多步扩散模型或GAN。

**阅读价值：**可作为研究低采样步数图像生成的实现参考，具体比较教师蒸馏与独立训练两条路线，以及感知损失、求解器、目标网络更新和离散步数调度的影响；附录提供理论推导、训练配置和零样本编辑方法。

**证据与限制：**证据集中于所列图像数据集，未验证音频、视频或临床应用；编辑主要以示例展示。单步优势针对特定比较方法，仍有多步扩散模型和GAN取得更低FID。连续时间训练的附录实验为稳定优化使用预训练EDM初始化，不能与主实验从随机初始化的独立训练混同；理论结论依赖光滑性、误差界等假设。

[原文](https://arxiv.org/pdf/2303.01469)
