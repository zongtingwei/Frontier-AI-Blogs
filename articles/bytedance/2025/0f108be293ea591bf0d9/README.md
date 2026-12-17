# Seed3D 1.0：单图生成可用于仿真的高保真3D资产

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-23

Seed3D 1.0 以 DiT 为基础，经三阶段数据处理，用 VAE 与 DiT 生成闭合流形几何、MMDiT 生成多视图一致纹理，并从多视图图像估计反照率、金属度和粗糙度等 PBR 材质。官方比较中，1.5B参数模型被报告优于3B参数的 Hunyuan3D-2.1；14名评估者基于43张输入图的多维评分也均更高。模型可经尺寸校准导入 Isaac Sim，并按布局逐物生成完整场景。

### 用途

可用于从参考图批量构建带几何、纹理和 PBR 材质的仿真资产，支持抓取接触测试、合成操作数据和 VLA 多视图评测，也提供从单物体扩展到场景生成的流程。

### 证据与限制

性能和 SOTA 表述来自官方定量、定性及人评，正文未完整披露全部基准设置；Isaac Sim 中的物理与抓取实验不等于真机验证。团队承认生成精度和泛化仍待提高，大规模自动高质量场景生成尚处早期探索。

[原文](https://seed.bytedance.com/en/blog/seed3d-1-0-released-generate-high-fidelity-3d-models-from-single-images-featuring-sota-texturing)
