# 加速 Python 物理仿真

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-28

文章介绍当时开源的 mujoco-py 1.50.1.0，为 MuJoCo 提供 Python 3 接口，新增高效并行仿真、GPU 无显示器渲染及底层数据结构访问。实现利用 OpenMP、Cython 与 NumPy 降低批量仿真和数据访问开销，官方报告无显示器 GPU 渲染较 CPU 约快 40 倍，可每秒生成数百帧合成图像。文章还提供域随机化纹理与实验性 VR 交互示例。

### 用途

为机器人研究中的仿真吞吐、合成视觉数据生成和 Python 接口性能优化提供工程参考。

### 证据与限制

性能数字对应当时版本和比较设置，正文未完整列出测试硬件；VR 支持当时属于实验性质，接口与兼容性不能视为当前承诺。

[原文](https://openai.com/index/faster-physics-in-python)
