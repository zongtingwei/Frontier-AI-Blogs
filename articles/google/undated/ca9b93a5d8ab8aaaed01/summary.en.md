---
article_id: ca9b93a5d8ab8aaaed01
source_content_hash: 0151f675e3fd80ec551e194985bf255d88592db2694ce3f12dce7c65957e4771
source_summary_hash: 5d2480a2ebcb979983799fa172b14f760b50dd41019efe66af98bb81af227c6a
generated_at: '2026-11-19T05:36:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Russian government-backed attackers ramped up cyber operations beginning
  in 2021 during the run up
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-19T05:36:52+00:00'
  input_hash: 789823a78ffdce323be797198e2d1b27f113b84ff8a2a8b1b308b713a1e7a86f
---

# Google’s “Fog of War” Report: How the Russia–Ukraine Conflict Reshaped the Cyber Threat Landscape

Released in February 2023 by Google’s Threat Analysis Group (TAG), Mandiant, and Trust & Safety, the report reviews cyber threats during the first year of the war: in 2022, phishing against Ukrainian users rose 250% from a 2020 baseline and phishing against users in NATO countries rose more than 300%, while Mandiant observed more destructive attacks in the first four months of 2022 than in the previous eight years combined, involving at least six wipers such as CADDYWIPER and INDUSTROYER.V2 and actors including FROZENBARENTS (Sandworm/GRU), FROZENLAKE (APT28), COLDRIVER, FROZENVISTA, PUSHCHA (Belarus), and SUMMIT (Turla/FSB). Google also reported action against more than 1,950 Russian information-operation activities on its platforms in 2022, 93.1% involving Russian-language content and primarily aimed at sustaining domestic Russian support for the war; it discusses the IRA, KRYMSKYBRIDGE, news entities linked to Russian intelligence, suspected hacktivist–GRU connections, and parallel attack-and-influence operations such as the Zelensky deepfake video. The report says Conti splintered and ultimately shut down after declaring support for Russia, the ransomware ecosystem developed more specialized roles, and the anticipated surge in ransomware attacks on US and NATO critical infrastructure did not materialize; it also predicts with high confidence that Russia would continue attacking Ukraine and NATO partners in 2023.

## Practical use

Security teams can use the report as threat intelligence on six groups of GRU-, FSB-, and Belarus-linked actors, their TTPs, the surge in phishing, and the combined use of destructive attacks, information operations, and hacktivist fronts. It also offers Google’s experience handling information operations and state media as a reference for assessing an organization’s exposure to targeted phishing and wipers.

## Evidence and limitations

The data come mainly from Google’s own products, including Gmail, Safe Browsing, and YouTube, and from Mandiant incident response rather than industry-wide statistics; phishing increases use a 2020 baseline and cover only activity visible to TAG. Observations and assessments of NATO critical-infrastructure attacks and ransomware trends reflect the report’s publication date, while its 2023 outlook is a confidence-labeled prediction requiring later verification; actor names and attribution follow Google/Mandiant’s own frameworks, and other organizations may reach different conclusions.

[Source](https://services.google.com/fh/files/blogs/google_fog_of_war_research_report.pdf)
