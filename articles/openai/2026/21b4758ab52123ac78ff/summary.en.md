---
article_id: 21b4758ab52123ac78ff
source_content_hash: 8d1d4597075665290bcc831b98412a20e26806b77483ce0f405262f4bfff76ad
source_summary_hash: 708816531423d9d44b7d90905b939a6f485b62ef16c64c81552798ed40893fa2
generated_at: '2026-12-16T03:46:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 99% of 325 reviewed tasks were rated safe
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:14+00:00'
  input_hash: d9de9f6a69c16708f1e20e1e03d77002dcf40ea1c4bbb318d403ba5145726ec0
---

# Advancing computer-use agents for healthcare teams

OpenAI's blog introduces a computer-use agent for healthcare that can click, type, and run multi-step workflows across EHRs, insurance portals, and other applications. Company-reported evaluations show GPT-6 Astra rated safe on 99% of 325 EHR inbox tasks and very/extremely helpful on 93% of 646 assessments, scoring 94.3% on Stanford's HealthAdminBench, while the cheaper GPT-6 Luna (98% lower cost) scored 91.8%. The blog also describes development and pilots with CVS Health, Abridge, Cigna Healthcare, and Ambience on prior authorization, referrals, and discharge planning.

## Practical use

Readers can learn evaluation methods, cost data (e.g., 8.5 cents per task), and deployment approaches for computer-use agents in administrative and clinical workflows; developers can consult OpenAI's computer-use API guide and CVS's open-source Agent Kit, and organizations can review safety controls like HIPAA compliance, approval configurations, and audit logs.

## Evidence and limitations

The evaluations are officially self-reported and use synthetic patient data in demos; HealthAdminBench is an independent benchmark, but clinical safety ratings rely on reviewer judgment. Partner case studies cover development, pilots, or specific production workflows, so results and availability vary by organization and cannot be taken as evidence of general clinical efficacy.

[Source](https://openai.com/index/advancing-computer-use-for-healthcare-teams)
