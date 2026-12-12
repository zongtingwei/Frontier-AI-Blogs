---
article_id: a82705d32c605f940a4f
source_content_hash: 39fad07b9689ebf4bc9b2081eeb5afe71513a6695d9afaea21393657b64b250e
generated_at: '2026-12-11T03:19:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 39fad07b9689ebf4bc9b
source_anchor: Taken together, HY-World 1.5 generates long-horizon streaming video
  at 24 FPS with superior consistency
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:20+00:00'
  source_content_hash: 39fad07b9689ebf4bc9b2081eeb5afe71513a6695d9afaea21393657b64b250e
  reading_scope: full_text
---

# HY-World 1.5 技术报告：实时交互式世界建模框架

腾讯混元发布的技术报告介绍 HY-World 1.5，核心为流式视频扩散模型 WorldPlay，将交互式世界生成建模为下一块（每块16帧）预测任务，解决实时速度与长期几何一致性难以兼得的问题。方法包含四项设计：双动作表示（离散键盘信号加连续相机位姿，后者经 PRoPE 注入注意力）、重构上下文记忆（结合时间记忆与空间记忆，并用时间重写位置编码让久远帧保持影响）、WorldCompass 强化学习后训练（clip级 rollout、动作跟随与视觉质量互补奖励、DiffusionNFT 算法）、以及 Context Forcing 蒸馏（对齐师生模型的记忆上下文以消除分布不匹配，实现4步去噪）。训练数据为32万条视频（AAA游戏录制17万、DL3DV 真实3D 6万、UE合成4D 5万、Sekai真实视频4万），经质量过滤与多模态标注。推理采用8卡序列/注意力混合并行、流式渐进 VAE 解码与量化加速，实现24 FPS 长时程流式生成。评测用600个测试样例，短期（61帧）与长期（≥250帧，循环轨迹回访）指标显示完整模型在 PSNR、SSIM、LPIPS 及位姿精度上优于 CameraCtrl、SEVA、Gen3C、VMem、Matrix-Game-2.0 等基线，人评中相对 GameCraft、Matrix-Game-2.0、ViewCrafter、Gen3C 的偏好率为72.9%–92.1%，但略低于未蒸馏的双向教师（48.1% vs 51.9%）。模型支持第一与第三人称、真实与风格化场景，并可结合 WorldMirror 做3D重建、文本触发动态事件与视频续写。

**阅读价值：**可用于了解实时交互世界模型的完整技术路线：动作表示与记忆机制设计、面向世界模型的 RL 后训练框架、记忆感知模型的蒸馏方案，以及多 GPU 流式推理工程优化；评测协议（循环轨迹回访一致性）与基线对比数据可作为相关研究的参考基准。

**证据与限制：**报告为腾讯官方自述，主结果基于其自建600条测试用例与人评，未说明第三方复现；消融细节指向未随附的 WorldPlay 与 WorldCompass 论文；24 FPS 性能依赖8卡多 GPU 与量化等工程配置；长期一致性指标基于循环轨迹回访的生成帧对比，不等于真实3D重建精度；3D重建应用依赖外部 WorldMirror 管线。

[原文](https://3d-models.hunyuan.tencent.com/world/world1_5/HYWorld_1.5_Tech_Report.pdf)
