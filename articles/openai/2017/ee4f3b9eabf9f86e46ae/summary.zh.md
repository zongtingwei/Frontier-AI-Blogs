---
article_id: ee4f3b9eabf9f86e46ae
source_content_hash: ef42d975a759af949cfe8d11e7a6845808fe90e364cbfc32d307a5ebfd6998fa
generated_at: '2026-11-13T15:45:58+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: ef42d975a759af949cfe
source_anchor: randomize the simulator to expose the model to a wide
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:58+00:00'
  source_content_hash: ef42d975a759af949cfe8d11e7a6845808fe90e364cbfc32d307a5ebfd6998fa
---

# 通过域随机化将仿真视觉模型迁移到真实机器人

报告研究视觉域随机化：在MuJoCo中随机改变物体位置、干扰物、非写实纹理、灯光和相机参数，用改造的VGG-16从单张RGB图像回归物体位置，并检验模型能否无需真实图像微调而迁移到现实；多数实验使用ImageNet预训练权重，也专门比较了随机初始化。针对八种几何物体的480张真实图像，报告给出平均约1.5厘米的定位误差，并分别测试单物体、干扰物和部分遮挡场景；消融显示纹理种类不足或训练时缺少干扰物会明显降低迁移效果，相机随机化带来改善，而数据充分时从零训练可接近预训练模型。定位网络配合现成运动规划器，在Fetch机器人上使用两个较稳定的检测器完成40次抓取中的38次，另一个罐头目标实验成功9次、共10次，但这验证的是受限桌面场景中的定位与预设抓取流程，固定桌高、已知目标形状和尺寸以及大致匹配的相机视角仍是前提，并非通用操作策略的端到端迁移。

**阅读价值：**为减少机器人视觉标注需求提供合成数据训练参考，消融结果可帮助优先配置纹理多样性与干扰物，而真实定位和抓取实验展示了如何分阶段验证感知迁移及其操作价值。

**证据与限制：**真实图像测试使用固定相机位置，仿真固定桌高，任务实质受限于桌面位置估计，未验证完整姿态估计或任意视角。真实误差高于仿真的0.3至0.5厘米，部分遮挡类别误差较大；抓取试验规模有限且选用较稳定检测器，不能推广为接触密集或更高精度操作的成功率。

[原文](https://arxiv.org/pdf/1703.06907)
