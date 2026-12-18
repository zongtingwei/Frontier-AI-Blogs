# 能量模型（EBMs）的隐式生成与泛化方法

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-03-21

博客介绍OpenAI在能量模型稳定与可扩展训练上的进展：采样采用基于Langevin dynamics的迭代精炼，在低温下样本质量可与GAN竞争，同时具备似然类模型的模式覆盖特性。实验显示EBM可生成图像并补全、类间形变，生成多步稳定的机器人动力学轨迹并给出多样化未来；在分布外分类测试中优于Flow和自回归似然模型，条件EBM分类对对抗扰动具有较好泛化。

### 用途

了解EBM的采样机制、相对GAN/VAE/Flow的优劣势（自适应计算时间、不受生成器网络限制、可通过product of experts组合），以及训练实践中的经验教训，可指导生成建模方法选择与研究参考。

### 证据与限制

样本质量比较为定性描述，未见具体量化指标；对抗泛化结论限于所测数据集；博客自述经验观察属初步证据，作者明确表示不确定其正确性；组合性实验仅限形状大小与位置的初步合成。

[原文](https://openai.com/index/energy-based-models)
