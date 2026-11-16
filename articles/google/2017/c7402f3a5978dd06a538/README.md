# DeepMind Health规划可验证数据审计

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-03-09

博客提出为DeepMind Health建设Verifiable Data Audit：把每次数据使用及理由写入仅可追加的账本，以密码学哈希和树状结构支持第三方核验，并计划提供实时查询与异常告警界面。方案借鉴区块链但依靠医疗机构等可信方验证，避免去中心化计算成本，并计划使用开源Trillian。作者列出无日志盲区、不同群体访问视图及跨系统审计互操作三项挑战。

### 用途

为敏感健康数据治理提供审计架构参考，把用途授权、完整性验证、实时监督和FHIR互操作问题放在同一设计中讨论。

### 证据与限制

全文主要是建设计划而非已验证的部署成果；可信性依赖完整捕获所有数据访问、代码与数据中心审计及硬件保障，患者摘要展示和跨系统无缺口日志仍是未解决问题。

[原文](https://deepmind.google/blog/trust-confidence-and-verifiable-data-audit)
