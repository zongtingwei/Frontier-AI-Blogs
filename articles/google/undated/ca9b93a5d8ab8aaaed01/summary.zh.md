---
article_id: ca9b93a5d8ab8aaaed01
source_content_hash: 0151f675e3fd80ec551e194985bf255d88592db2694ce3f12dce7c65957e4771
generated_at: '2026-11-19T05:32:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0151f675e3fd80ec551e
source_anchor: Russian government-backed attackers ramped up cyber operations beginning
  in 2021 during the run up
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:30+00:00'
  source_content_hash: 0151f675e3fd80ec551e194985bf255d88592db2694ce3f12dce7c65957e4771
  reading_scope: full_text
---

# Google《战争迷雾》报告：俄乌冲突如何重塑网络威胁格局

报告由 Google 威胁分析组（TAG）、Mandiant 与 Trust & Safety 联合发布于2023年2月，总结俄乌开战一年来的网络威胁变化。政府支持攻击者方面：2022年针对乌克兰用户的钓鱼活动较2020年基线增加250%，针对北约国家用户增加超过300%；Mandiant 在2022年前四个月观测到的破坏性攻击（至少六种 wiper，如 CADDYWIPER、INDUSTROYER.V2）超过此前八年总和，攻击者包括 FROZENBARENTS（Sandworm/GRU）、FROZENLAKE（APT28）、COLDRIVER、FROZENVISTA、PUSHCHA（白俄罗斯）与 SUMMIT（Turla/FSB）。信息操作方面：Google 2022年在自家平台处置超过1,950起俄罗斯 IO 活动，93.1%为俄语内容，主要目标为维持俄国内对战争的支持，涉及 IRA、KRYMSKYBRIDGE 及与俄情报机构关联的新闻实体；报告还记录了 hacktivist 与 GRU 的疑似关联及 Zelensky 深伪视频等攻击与 IO 并行案例。网络犯罪方面：Conti 因宣布支持俄罗斯而内部分裂并最终关闭，勒索软件生态出现专业化分工，针对美北约关键基础设施的勒索攻击未如期激增。报告最后给出2023年前瞻评估：高置信度认为俄将持续攻击乌克兰与北约伙伴。

**阅读价值：**为安全团队提供俄乌战争背景下的威胁情报参考：可据此了解 GRU、FSB、白俄罗斯背景等六类攻击者的 TTP 与钓鱼激增数据，理解破坏性攻击与信息操作、hacktivist 前台组合运作的模式，并参考 Google 对 IO 处置与国家媒体应对措施的经验，用于评估自身组织面临的定向钓鱼与 wiper 风险。

**证据与限制：**数据主要来自 Google 自有产品生态（Gmail、Safe Browsing、YouTube 等）与 Mandiant 事件响应观测，非全行业统计；钓鱼增幅以2020年为基线，仅覆盖 TAG 可见活动；针对北约的关键基础设施攻击、勒索软件趋势等均基于报告发布时点的观测与评估，其中的2023年前瞻判断属于置信度标注的预测，事后情况需另行验证；各攻击者命名与归因为 Google/Mandiant 自有体系，其他机构可能有不同结论。

[原文](https://services.google.com/fh/files/blogs/google_fog_of_war_research_report.pdf)
