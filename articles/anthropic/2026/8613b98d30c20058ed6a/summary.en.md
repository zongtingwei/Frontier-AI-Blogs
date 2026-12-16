---
article_id: 8613b98d30c20058ed6a
source_content_hash: a627091f0f3eafbd38a72479b6e9b26b6e36124ab5c4dce33e8eb4d759fa3564
source_summary_hash: ac5d6cee1ff74e06befb1e50cb4a3a3d5952593228eebf5e10bcc786c6cb52ac
generated_at: '2026-12-16T03:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: at least 15 were recorded as having arrived in Russia
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:22+00:00'
  input_hash: cf99f3a167b643bf84967ed9d11f055a7e88cf8b0a2cd5f4802a44a43610bccd
---

# Disrupting the use of Claude in a deceptive recruitment operation for Russia's war in Ukraine

Anthropic's threat intelligence report describes dismantling GTG-23003, a recruitment network run by Moscow-registered company Skala Technologies LLC that was detected using Claude in September 2026 to build a CRM, write scripts in three languages, develop a monitoring app called OneClickVisa, and plan transit routes through multiple countries to Russia. The operation lured economically struggling jobseekers from Zimbabwe, the DR Congo and elsewhere with non-combat roles such as drivers and plumbers, offering one-time bonuses of about $15,000; around 190 people entered the process in September 2026, and at least 15 were recorded as having arrived in Russia. Anthropic, OpenAI, and Meta each banned related accounts and shared intelligence.

## Practical use

Helps AI platforms, social media companies, payment providers, and security teams recognize cross-platform tactics and evasion strategies used in deceptive recruitment; included IoCs and YARA rules can detect OneClickVisa app files, and the case shows that individually benign-looking requests must be assessed at the overall level to uncover abuse.

## Evidence and limitations

Facts rest on Anthropic's internal records, static app analysis, and information provided by Meta; authenticity of some documents (such as an apparent military letter) could not be independently confirmed, and whether promised wages were actually paid is unverified. The report is a single company's investigative conclusion, and complete disruption of the network is not confirmed.

[Source](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
