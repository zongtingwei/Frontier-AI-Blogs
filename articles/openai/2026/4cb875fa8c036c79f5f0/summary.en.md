---
article_id: 4cb875fa8c036c79f5f0
source_content_hash: d68fefb72f57882642b2590a5a2736a3f059a6aa2dbec1adbf2f9981deef5ef5
source_summary_hash: 7521ca0bbb3beff014440466a9ab7b13dbafa3139d21d0755be1eecfbbb6d9e5
generated_at: '2026-12-18T01:58:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 87% of NightFalcon findings were confirmed vulnerabilities that were
  fixed, with the remainder assessed as benign
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:54+00:00'
  input_hash: 630a06c70c91e67565685424cd1a099bd12380be6d99b5f14d61e066dba32896
---

# Intuit and OpenAI build NightFalcon to secure complex workflows

Intuit and OpenAI jointly built NightFalcon, an AI security review system built on OpenAI models provided by Daybreak Red and Daybreak Blue. It first maps an application's services, data, and workflows via a code graph, with teams supplying policies and authorization rules as review context; agents then trace business workflows to find authorization gaps, excessive permissions, and missing authentication, and high-severity findings undergo adversarial review by an independent agent. Intuit reports 87% of its findings were confirmed vulnerabilities that were fixed, most commonly authorization gaps (~30%), excessive permissions (~20%), and missing authentication (~1/7).

## Practical use

Security teams can reference the workflow design (code graph, policy context, adversarial review) to find authorization-type vulnerabilities in complex business workflows spanning services and codebases; NightFalcon is open sourced, so other teams can build on the method and contribute workflow examples, feedback, and code improvements.

## Evidence and limitations

The 87% fix rate and finding-type breakdown are Intuit self-reported figures, not independent evaluations. The system targets authorization, permission, and authentication vulnerabilities that depend on business context, does not cover all vulnerability types, and was validated in Intuit's environment, so results may differ for teams reusing it.

[Source](https://openai.com/business/customer-stories/intuit)
