---
article_id: ce3196f1528908d6b2e6
source_content_hash: 432a5bf1d3f3e50e8f41f4c1c2f8776190d8b2395747d8decab1eea73ec4ec1d
source_summary_hash: 0b6ddeea412f05701d250a93f9d18e3208cc73bdabcc3f98ba2ebeeb9367e58a
generated_at: '2026-11-16T15:50:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a qualitative analysis of approximately 200 observed incidents of misuse
  reported between
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 0a188f64160a15e2518938b4b77bfe91c6038f4632d8444285f764ad2b927bc8
---

# Generative AI Misuse: A Taxonomy of Tactics and Insights from Real-World Data

Researchers from Google DeepMind, Jigsaw, and Google.org analyzed roughly 200 media-reported misuse incidents (191 after deduplication) from January 2023 to March 2024, building a taxonomy of generative AI misuse tactics. It distinguishes 10 tactics that exploit GenAI capabilities (e.g., impersonation, sockpuppeting, appropriated likeness, NCII, CSAM, falsification, counterfeits, IP infringement, scaling, targeting) from 8 tactics that attack the systems themselves (e.g., prompt injection, jailbreaking, poisoning, model extraction). Key findings: about 90% of cases exploit system capabilities rather than attacking them; the most common tactics involve manipulating depictions of people and falsifying evidence; the top goals are manipulating public opinion (27%), profit (21%), and fraud (18%); most misuse requires no advanced technical skill. The report also catalogs goal-organized abuse strategies (e.g., disinformation, content farms, celebrity scam ads, digital resurrection) and proposes non-technical interventions such as prebunking.

## Practical use

Useful for trust-and-safety teams, policymakers, and researchers to understand real-world GenAI misuse tactics, motives, and combined strategies, informing safety evaluations, adversarial testing, and targeted mitigations; the appendix offers a citable framework with complete lists of goals and strategies.

## Evidence and limitations

Data come entirely from media reports, so coverage bias likely undercounts covert attacks and low-visibility harms; the analysis is a snapshot (Jan 2023–Mar 2024), not longitudinal; motive inference depends on reporting context. Most cases involve text-prompt models rather than true multimodal use, and only two attacks on systems were documented, so actual counts may be higher.

[Source](https://arxiv.org/pdf/2406.13843)
