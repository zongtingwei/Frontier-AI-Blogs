---
article_id: 386e34a7513e1735a65e
source_content_hash: a4c58fadadfd4b7165e1a45d2765819527dbe1d2f35275cfe980cb1aab065f6d
source_summary_hash: 2187c47d245707bd6ae50addb23d4563b24b57ae31d7e19f126625f308ebda46
generated_at: '2026-11-13T10:50:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Deep research is a new agentic capability that conducts multi-step
  research on the internet for complex tasks.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: f24d9fc6d7022fbe6394e589a10f5af3f04b4f85f661da1f651db855ec1ec28b
---

# Deep research System Card

The article summarizes pre-deployment safety work for deep research, including external red-teaming, preparedness evaluations, and risk mitigations. At the time, the feature was based on an early o3 optimized for browsing, capable of multi-step retrieval and analysis of web pages, images, and PDFs, reading user files, and running Python on data. Evaluations focused on prompt injection, privacy, and code execution risks, with all four preparedness ratings at medium; additional manual probing and automated testing preceded broader rollout.

## Practical use

Offers a risk checklist for evaluating web-connected research agents, especially incremental risks from external web instructions, exposed personal information, and code execution.

## Evidence and limitations

The input is a system-card overview without specific attack success rates, mitigation effectiveness, or test coverage; medium ratings and pre-release testing do not mean these risks have been eliminated.

[Source](https://openai.com/index/deep-research-system-card)
