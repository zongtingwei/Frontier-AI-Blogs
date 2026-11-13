---
article_id: 5d59cbafab7dbd2a6bf2
source_content_hash: 219cb9732a3dbb18f155861bb2349f170b1224c66750c162bb27337b2ccd5bac
generated_at: '2026-11-13T15:11:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 219cb9732a3dbb18f155
source_anchor: the attack lowers the key-recovery cost of HAWK-512 from 2150 to 2108
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:16+00:00'
  source_content_hash: 219cb9732a3dbb18f155861bb2349f170b1224c66750c162bb27337b2ccd5bac
---

# HAWK-n 密钥恢复归约到维数 n/2+1 的 SVP：技术报告

报告给出对格签名方案 HAWK（NIST 后量子签名竞赛第三轮候选）的密钥恢复攻击：从公钥 Q=B*B 出发，利用非平凡 Galois 对合 τ:ζ→−ζ 构造 τ-上闭胞格 Λ，其秩为 n（n 为环次数），并证明该格同构于近超立方格 √(n/4)·Z^(n/2+1)⊕√(n/2)·Z^(n/2−1)。秘密上闭胞 Vτ=B⁻¹τ(B) 是该格的最短向量（长度与密钥分布无关）；再用 Ducas 块归约和 van Gent–Pulles 下降恢复等价密钥，得到无条件、确定性多项式归约：HAWK-n 密钥恢复仅需 poly(n) 次维数至多 n/2+1 的精确 SVP 预言机调用。按规范的门数模型，HAWK-512 密钥恢复成本从 2^150 降至至多 2^108，HAWK-1024 从 2^288 降至至多 2^182。作者实现了端到端攻击，在单台 96 核服务器数小时内完整恢复 HAWK-256 密钥；对 HAWK-512（证明预言机维数 257）未做实验。攻击不适用于 Falcon，也不适用于 (Z/m)× 为循环群的导体（m=pk 或 2pk）。

**阅读价值：**可用于评估 HAWK 类基于 module-LIP 的格签名的真实安全边界：报告提供完整的数学构造（§4–6）、成本核算表（Table 1）、开源端到端攻击实现与逐级校验脚本，密码学研究者可据此复核 HAWK 参数估计、验证 τ-上闭胞方法的适用条件，以及理解为何该构造无法迁移到 Falcon 等 NTRU 型方案（附录 F）。

**证据与限制：**门数估计（2^108、2^182）依赖 AGPS20 模型和 dimensions-for-free 等启发式假设，且两侧均只计 SVP 预言机调用，不计多项式时间算术、内存访问与进度因子；附录 C 的 GSA-intersect 启发式估计（τ-cocycle 攻击 HAWK-512 约 2^80.8 门、blocksize 205）未经模拟器校准——±10 的校准仅针对密钥格。另有针对构造失效导体的 c-cocycle 估计（附录 C），块长约为 β_key 的 0.69–0.73，属两类不同的启发式估计，不应混淆。实际密钥恢复实验仅覆盖 HAWK-256，且使用启发式格归约替代可证明的 LIP 求解器；报告注明论文大部分数学发现为 AI 辅助完成。

[原文](https://assets.claude.com/e8d50c167ad47beeb03d6109a4a484be95cb38ea.pdf)
