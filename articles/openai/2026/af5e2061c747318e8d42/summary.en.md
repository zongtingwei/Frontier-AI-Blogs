---
article_id: af5e2061c747318e8d42
source_content_hash: 5df3b37b57e446f95d5a0c879f67d70ee1418abfa5a30d082a47b98d46fb7ded
source_summary_hash: 7fdac2615fbd947f25c9d419b72d3b8e7ed5c85d97fc399292c0b6e3d93a006f
generated_at: '2026-11-13T15:23:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-Rosalind-5.5 is incrementally trained from GPT-5.5 with training
  data related to beneficial
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 48f3977d91d4894b9a4e4736590637876b68422aa4d2e358f8b1893f289b1ef7
---

# GPT-Rosalind-5.5 System Card: A Reasoning Model for Life Sciences Research Under Restricted Deployment

GPT-Rosalind-5.5 is a frontier reasoning model incrementally trained from GPT-5.5 for biology, drug discovery, and translational medicine, offered as a research preview only to vetted research institutions, qualified scientists, and government partners; it is trained not to refuse complex biology queries, with trusted access serving as its primary safeguard. Reported beneficial-capability scores are 27.5% pass@1 on a multimodal medicinal chemistry evaluation versus GPT-5.5's 25.1%, 21.6% on the Genebench genomics-agent evaluation versus 20.4%, 63.4% on the externally expert-reviewed LifeSciBench versus 58.8%, and 63.2% on the proprietary, uncontaminated Labwork Bench wet-lab troubleshooting evaluation versus 55.8%, while using fewer tokens in most scenarios. Preparedness evaluations classify its biological and chemical capabilities as High but below Critical, with cybersecurity capabilities no higher than GPT-5.5; safeguards include trusted-access screening, model-level biological and cybersecurity boundaries, monitoring, review and access revocation, and contractual safety requirements, without a real-time automated blocking monitor.

## Practical use

The report illustrates capability boundaries and evaluation design for specialized frontier life sciences models through multimodal medicinal chemistry tests, long-horizon genomics-agent tasks, expert-written wet-lab protocol troubleshooting data comprising 52 protocols with three questions each, and a nonpublic biological-risk knowledge set developed with Gryphon Scientific on which cons@32 was 81.1%. Its rationale for using 50% accuracy as a biological-risk concern threshold provides a concrete reference for designing AI biological-capability evaluations and safety frameworks.

## Evidence and limitations

All capability figures are OpenAI-reported benchmark results rather than wet-lab validation or clinical outcomes; access is limited to a research preview for trusted organizations, evaluation data and prompt details are undisclosed, and Labwork Bench and the protein-binding dataset are proprietary. The model performed substantially below the Ledidi baseline on DNA sequence design, with pass@1 of 13.64%, and below GPT-5.5 on virology multiple-choice questions; an August 19, 2026 correction revised GPT-5.5's hard-negative protein-binding prediction pass@4 from 0.4% to 1.48%, illustrating the risk of errors in early reports.

[Source](https://deploymentsafety.openai.com/gpt-rosalind-5-5/gpt-rosalind-5-5.pdf)
