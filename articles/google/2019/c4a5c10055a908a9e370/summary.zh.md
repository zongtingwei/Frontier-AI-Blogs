---
article_id: c4a5c10055a908a9e370
source_content_hash: b10762ab881acc8882a199f5dec697d6f7e25215f0847a2c0f378e1c01cba24c
generated_at: '2026-11-16T15:44:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b10762ab881acc8882a1
source_anchor: large Generative Adversarial Networks trained on the complex Kinetics-600
  dataset are able to produce video samples
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:37+00:00'
  source_content_hash: b10762ab881acc8882a199f5dec697d6f7e25215f0847a2c0f378e1c01cba24c
  reading_scope: full_text
---

# DVD-GAN报告：基于双判别器GAN的复杂视频生成

报告提出Dual Video Discriminator GAN（DVD-GAN），在BigGAN架构基础上引入可扩展的视频生成器与双判别器：空间判别器DS随机抽取k=8个全分辨率帧逐帧评分，时间判别器DT对经2×2平均池化降采样的整段视频评分，从而大幅降低判别器需处理的像素量（128×128、48帧视频减少58%）。模型在约50万视频、600类的Kinetics-600数据集上训练，用32至512个TPU副本、Adam优化器训练12至96小时，可生成最高256×256分辨率、最长48帧（约4秒）的视频。主要结果包括：Kinetics-600类条件视频合成基准（如12帧/64×64无截断FID 0.85、IS 53.81；48帧/64×64 IS 104.09），UCF-101合成IS 32.97超过此前最优（TGANv2为24.34），帧条件预测模型DVD-GAN-FP在Kinetics-600上FVD 69.15优于Video Transformer的170±5，但在BAIR机器人推物数据集上FVD 109.8略差于Video Transformer的94±2。报告还指出UCF-101上的IS提升部分来自对训练数据的记忆化，建议以更复杂多样的Kinetics-600作为生成视频建模基准。消融实验显示DT的4×4降采样和随机裁剪会显著降低IS，DS的k增至8以上收益递减。

**阅读价值：**了解视频GAN的可扩展判别器分解设计（空间/时间分工）及其对计算量的具体节省；获取Kinetics-600视频合成的首批量化基准数值与消融结论，可用于对比后续视频生成方法的评测设置；报告中关于UCF-101记忆化与指标失效的分析对评测数据集选择有参考价值。

**证据与限制：**结果基于2019年报告当时在TPU pod上训练的模型，所报FID/IS/FVD依赖特定I3D或C3D特征提取器，不同长度视频的指标不可直接比较；Kinetics-600合成结果无先前工作可对比，属自建基线；UCF-101的IS提升部分源于训练数据记忆化，不能视为泛化能力证据；FVD比较使用了与原FID实现不同的设置（avgpool特征、Kinetics-600训练的I3D等）。

[原文](https://arxiv.org/pdf/1907.06571)
