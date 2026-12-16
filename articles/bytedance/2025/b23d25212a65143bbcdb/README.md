# Dora：面向3D形状VAE的锐边采样与评测基准技术报告

[字节豆包 报告目录](../../../../indexes/zh/bytedance/reports.md) · [原始 PDF](files/be98ebfb30ea3ee07ee4a7e8ba94a2bb6c87608f283b8737505221a4c8579dbd.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-03-24

该报告提出Dora-VAE，针对基于Vecset的3D形状变分自编码器因均匀点采样丢失几何细节的问题，引入Sharp Edge Sampling（SES）：通过检测网格上二面角超过阈值（报告设τ=30）的显著边并采样其顶点及插值点，与均匀采样点合并形成密集点云；并设计双交叉注意力（DCA）架构分别编码显著点与均匀点后求和，生成潜码。模型基于3DShape2VecSet，在Objaverse约40万网格上用32块A100训练两天。报告同时提出Dora-bench，按显著边数量将GSO、ABO、Meta、Objaverse测试形状分为四个细节等级（每级约800样本），并引入SNE指标衡量显著区域的法线图重建误差。结果显示：使用1,280个潜码时，Dora-VAE在Dora-bench各等级上F-score、CD和SNE均优于XCube-VAE†与Craftsman-VAE，重建质量接近潜码超10,000的XCube-VAE；消融实验验证SES与DCA均有效。下游应用中，基于Dora-VAE训练的0.39B参数DiT单图生3D扩散模型（32块A100训练三天）生成的几何细节优于基于Craftsman-VAE†训练的同条件模型。

### 用途

可用于了解如何通过重要性采样提升Vecset类3D VAE的细节重建能力，为设计紧凑潜空间的3D生成管线提供方法参考；Dora-bench与SNE指标可复用于更严格地评测3D VAE在不同几何复杂度下的重建质量。

### 证据与限制

报告结论基于其自建Dora-bench及Objaverse训练数据，评测集中在刚性物体网格重建，未涉及纹理或场景；仅1,280潜码设定，进一步压缩潜码时质量下降被作者列为局限；图像生3D对比仅覆盖报告选定基线，CLAY与Rodin Gen-1因实现不可得未参与比较。

[原文](https://arxiv.org/pdf/2412.17808)
