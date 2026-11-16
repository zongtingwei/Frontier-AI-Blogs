---
article_id: e7f98599ebc11ee7c661
source_content_hash: 4f6c60bafd65bf7f746a56ca3014898f82534215593175a9c912630bb132f01d
generated_at: '2026-11-16T15:47:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4f6c60bafd65bf7f746a
source_anchor: predicts hundreds of weather variables, over 10 days at 0.25° resolution
  globally, in under one minute
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:33+00:00'
  source_content_hash: 4f6c60bafd65bf7f746a56ca3014898f82534215593175a9c912630bb132f01d
  reading_scope: full_text
---

# GraphCast：基于图神经网络的中期全球天气预报模型技术报告

该报告介绍GraphCast，一种直接从ECMWF ERA5再分析数据训练的机器学习中期天气预报方法。模型采用“编码-处理-解码”结构的图神经网络（约3670万参数），以0.25°经纬度网格（赤道约28公里）、37个气压层输入最近两个天气状态，逐步预测未来6小时的天气状态，自回归滚动可生成10天预报，在单个Google Cloud TPU v4上不到一分钟完成。训练使用1979–2017年ERA5数据，采用逐步增加自回归步数（1到12步）的MSE课程训练，在32个TPU上约四周完成。评测以2018年起留存数据为准，GraphCast在1380个验证目标中90.3%优于当时最精确的确定性业务系统HRES，显著优于HRES的比例为89.9%（p≤0.05）；在热带气旋路径（18小时至4.75天配对误差显著更小）、大气河流IVT（短时效提升约25%，长时效约10%）和极端温度（5天及10天时效的precision-recall优于HRES，12小时不如）等严重事件预报上也表现更好，并与Pangu-Weather对比在252个目标中99.2%占优。报告还说明：排除50/100 hPa层后优势更明显（99.7%），MSE目标导致长时效预报模糊化（介于确定性预报与集合均值之间），用再训练近年数据可进一步提升2021年测试表现，且模型明确定位为对传统NWP的补充而非替代。

**阅读价值：**为理解基于GNN的全球中期天气预报的架构设计（多尺度多面体网格、自回归训练课程）、与数值预报系统公平对比的评测协议（HRES-fc0基准、同化窗口对齐）以及按变量、层次、区域的详细误差分析提供完整技术依据；代码与权重当时已在GitHub公开，可用于复现或开展后续气象AI研究。

**证据与限制：**GraphCast是确定性预报，MSE目标导致长时效预报模糊，未刻画极端事件的概率不确定性，报告指出概率化/集合式预报是关键后续方向；在平流层低气压层（50 hPa附近）和高海拔地区表现弱于HRES，原因尚不清楚；降水未作为优化目标，相关评测不构成性能声明；评测主要基于ERA5/HRES-fc0再分析与HRES存档数据（2018年为主），属于与历史业务系统的离线回溯对比，不代表实时业务运行结果；严重事件评测依赖跟踪算法实现，属参考性研究结论。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/Learning_skillful_medium-range_global_weather_forecasting.pdf)
