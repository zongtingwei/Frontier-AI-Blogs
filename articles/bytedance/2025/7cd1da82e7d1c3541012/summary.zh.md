---
article_id: 7cd1da82e7d1c3541012
source_content_hash: a22f9ea805b024e0124a62b9114b4ef4aa40738e462c03c4fb3a5e66f44f47f9
generated_at: '2026-12-16T04:06:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a22f9ea805b024e0124a
source_anchor: 'How Far is Video Generation from World Model:'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:48+00:00'
  source_content_hash: a22f9ea805b024e0124a62b9114b4ef4aa40738e462c03c4fb3a5e66f44f47f9
  reading_scope: full_text
---

# 视频生成距离世界模型有多远：物理定律视角的系统性评测报告

该报告由ByteDance Research、清华大学与Technion的研究者完成，系统研究基于扩散的视频生成模型能否仅凭视觉数据学习物理定律。作者构建了2D仿真测试床（Box2D与PHYRE），涵盖匀速直线运动、完全弹性碰撞、抛体运动三类确定性经典力学场景，以及多物体自由落体碰撞的组合泛化场景；从头训练DiT模型（22M至456M参数）配合固定的(2+1)D-VAE，训练数据从30K扩展到3M（组合场景至6M）视频，通过从生成视频像素解析速度计算误差量化评测。关键结果：分布内（ID）泛化随模型和数据规模近乎完美（匀速运动误差从DiT-S+30K的0.022降至DiT-L+3M的0.012，接近GT的0.010）；OOD误差高出ID约一个数量级（如3M数据下DiT-L为0.427）且扩大规模无明显改善；组合泛化随模板从6增至60，人工评估异常率从67%降至10%。深入分析发现模型表现为“案例式”泛化——模仿最近训练样本而非抽象规则，且案例匹配存在优先级：颜色>尺寸>速度>形状。附录实验显示，加入数值或文本条件不能改善OOD表现，微调Stable Video Diffusion同样OOD误差远大于ID，且该优先级顺序在使用CogVideo VAE时依然成立。

**阅读价值：**为评估视频生成模型的物理理解提供了可复用的定量评测框架（仿真测试床、像素级速度解析误差、人工异常率），可用于设计物理一致性测试；其“提高训练数据的组合多样性比单纯扩大数据量更有效”的结论，可为构建物理更真实的视频生成/世界模型的数据集与训练策略提供参考；“颜色>尺寸>速度>形状”的属性优先级发现可解释并帮助诊断现有模型的物体一致性问题。

**证据与限制：**结论基于简化的2D几何物体仿真和确定性经典力学场景，真实世界视频含复杂非刚性物体、纹理混淆因素，外推到真实场景需谨慎；模型规模和数据规模上限有限（DiT-XL 456M、6M视频），不能排除更大规模下行为改变；组合泛化依赖人工评估的主观判断（10名评估者按直觉标注）；报告自己指出视觉表征存在歧义时细粒度物理建模仍不准确；ODD场景外推困难的结论属于在特定实验设置下的观察，不构成对所有视频模型的普适否定。

[原文](https://arxiv.org/pdf/2411.02385)
