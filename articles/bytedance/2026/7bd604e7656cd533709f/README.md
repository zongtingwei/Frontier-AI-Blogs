# Seed3D 2.0：两阶段几何、统一 PBR 与部件级生成

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-23

Seed3D 2.0 用 Coarse-to-Fine 两阶段 DiT 分离整体结构和细节生成，并升级 VAE；统一 PBR 模型结合 MMDiT、MoE 与 VLM 材质先验，提升高分辨率纹理和材质分解。模型还支持部件分割与补全、关节建模、URDF 输出及场景组装。官方组织60名有建模经验的评估者，对6个基线、约200个案例盲测，几何偏好率均领先；纹理人评对主流基线胜率自69.0%起。

### 用途

为3D资产生成、物理仿真和可交互场景设计提供架构参考；当时可通过技术报告了解方法，并按文中路径使用火山引擎 API。

### 证据与限制

SOTA、偏好率和案例均为官方报告，缺少本文内独立复现；人评规模和测试分布有限。官方指出几何细节与泛化、遮挡和贴图错误、推理效率及真实场景应用仍有挑战。

[原文](https://seed.bytedance.com/en/blog/seed3d-2-0-released-higher-precision-and-greater-usability)
