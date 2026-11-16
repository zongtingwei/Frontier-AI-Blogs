---
article_id: eda056009d7e6c785489
source_content_hash: cd187334d81467ed4e7d3300d166b585ed951a5b25ca03b3965897d34daa63f0
source_summary_hash: 15b44f4a61e68d9a94fedf87066464ee1fd66c8ac1ac296d833d7ca803662aa2
generated_at: '2026-11-16T11:27:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Verify Apps is a cloud-based service that proactively checks every
  application prior to install
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:34+00:00'
  input_hash: 2aafd84ff63b8302d5dbac331b23d32835059cf4b0ffb55c669120754ecd3ec7
---

# How Android Detects and Removes Potentially Harmful Applications

The blog describes common types of potentially harmful Android applications, including backdoors, billing fraud, spyware, hostile downloads, and Trojans. The cloud-based Verify Apps service checked applications before installation and regularly rechecked devices, prompting removal when risks were detected and automatically deleting applications in limited cases; Google reported checking more than 6 billion installed applications and scanning around 400 million devices daily at the time, with over 99 percent of Android devices free of known potentially harmful applications in 2015.

## Practical use

The article helps explain how pre-installation checks, ongoing scanning, risk warnings, and automatic removal form an application protection workflow, while identifying common harmful application behaviors.

## Evidence and limitations

The coverage figures and device safety percentage are historical figures reported by Google. Being free of known potentially harmful applications does not establish the absence of unknown threats, and the article provides neither false-positive rates nor independent validation.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/shielding-you-potentially-harmful-applications)
