---
article_id: e338d5dbdb3e76ade524
source_content_hash: 7172a8329872591e96b5be6f87125023ee9f90cacbe51061eeffcfac02e58a6a
generated_at: '2026-12-16T04:06:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7172a8329872591e96b5
source_anchor: "I estimate that a 2048 bit RSA integer could\n                   \
  \                               be factored in less than a week"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:35+00:00'
  source_content_hash: 7172a8329872591e96b5be6f87125023ee9f90cacbe51061eeffcfac02e58a6a
  reading_scope: full_text
---

# 用不到一百万个含噪量子比特分解2048位RSA整数的资源估算报告

该报告（arXiv:2505.15917，Google Quantum AI 的 Craig Gidney）更新了作者2019年与 Ekerå 合作的量子分解 RSA-2048 成本估算，将所需物理量子比特从2000万降至约90万（报告对外报100万以留余量），运行时间从8小时改为不到一周。方法上，报告结合并精简了 Chevignard+Fouque+Schrottenloher 2024 的近似剩余数算术（用小素数集合与离散对数预计算把模乘化为模加）、Ekerå-Håstad 式周期查找（约 (0.5+ε)n 个输入逻辑比特）、叠加掩码抑制近似误差，并配合窗口化、延迟相位校正等优化。对2048位整数，报告给出 s=8、ℓ=21、约65亿个 Toffoli 门、峰值1409个逻辑比特的逻辑成本；物理层面假设0.1%均匀门错误率、表面码周期1微秒、控制系统响应10微秒，采用普通表面码热存储（每逻辑比特1352物理比特）、yoked surface codes 冷存储（430比特）、magic state cultivation 加 8T-to-CCZ 蒸馏供电6个工厂，估计每次 shot 约12小时，期望9.2次 shot，总计约4.96天。报告声称与 CFS24 相比 Toffoli 数降低超过100倍。

**阅读价值：**可用于了解量子威胁下 RSA-2048 的最新资源估算口径，为后量子密码迁移的时间规划提供参考；报告附有可运行的参考 Python 实现和 Zenodo 数据（Gid25），其近似模幂算法、算术优化和表面码布局 mock-up 对量子算法资源估算与容错架构研究有直接参考价值。

**证据与限制：**全部结果为理论成本估算与仿真验证，未在真实量子硬件上运行；成本依赖特定假设（最近邻方形网格、0.1%门错误率、1微秒表面码周期、均匀去极化噪声），且近似周期查找的成功率分析部分依赖随机化假设（Assumption 1、2）与数值实验，报告作者自述用约一周的数字已含保守余量；报告不意味着此类量子计算机现已存在。

[原文](https://arxiv.org/pdf/2505.15917)
