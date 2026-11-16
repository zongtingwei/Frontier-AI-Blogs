---
article_id: d97ad5f2b905000cd401
source_content_hash: 33a212a1fda2a530c10cf7daa269b8152cfa7031166f01a2a834c4b65dbd8487
generated_at: '2026-11-16T15:46:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 33a212a1fda2a530c10c
source_anchor: SRNN outperforms all the competing methods for speech modeling
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:40+00:00'
  source_content_hash: 33a212a1fda2a530c10cf7daa269b8152cfa7031166f01a2a834c4b65dbd8487
  reading_scope: full_text
---

# SRNN：结合随机状态空间层与确定性RNN的序列生成模型报告

该报告提出随机循环神经网络（SRNN），将确定性RNN（GRU实现）与非线性状态空间模型（SSM）按层堆叠：RNN捕获长期依赖，SSM层以马尔可夫结构建模随机潜变量z1:T，两者通过跳跃连接耦合生成观测。推断方面，报告利用真实后验的条件独立性设计结构化变分推断网络，采用后向递归GRU实现平滑（利用未来信息），并提出Resq参数化——学习变分均值相对预测先验均值的残差，以避免推断网络退化为模仿先验。在Blizzard和TIMIT语音数据上，SRNN（smooth+Resq）报告的ELBO下界分别约为≥11991和≥60550，大幅超过VRNN与RNN基线；在四个复调音乐MIDI数据集上与NASMC、TSBN等方法表现相当。

**阅读价值：**适合研究序列生成模型与结构化变分推断的读者，可了解RNN与SSM层分离设计、基于后验因子化构建推断网络的原理，以及Resq残差参数化解决KL项塌缩问题的技巧；报告附有完整实验设置（GRU单元数、KL退火方案、学习率等）和开源代码地址（github.com/marcofraccaro/srnn），可用于复现或改进随机RNN架构。

**证据与限制：**报告的结果均以ELBO证据下界形式报告（非重要性采样估计的对数似然），与部分竞争方法用重要性采样报告的数字不完全可比；评测限于特定预处理下的Blizzard、TIMIT原始音频和四个MIDI音乐数据集，语音结果主要基于单说话人（Blizzard）与630说话人（TIMIT）设置；实现基于Theano/Lasagne，训练耗时数据为当时硬件条件；作者自述平滑优于过滤、Resq在4个语音设置中3个有效，音乐数据集上差异较小，结论适用范围以这些实验为准。

[原文](https://arxiv.org/pdf/1605.07571)
