---
article_id: 8e9e684cd2650cb91943
source_content_hash: ac41f9f051b05998d5ce6d474646ff985c5ac1f3bbe78243f3f4b132d85463b1
source_summary_hash: 95026782bfe3098d5ec8052dff4d32f864a9fc80394ae0830774ead4dbaeca8c
generated_at: '2026-11-13T15:31:13+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: comparing outcomes for 39,849 patient visits performed by clinicians
  with or without access
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 607ea87caa8f383e669cb4091498bbdfd2d343cdf82ad4e3e25db1f2a22f44e0
---

# AI Consult: A Real-World Study of LLM-Based Clinical Decision Support in Nairobi Primary Care

OpenAI and Nairobi-based Penda Health evaluated AI Consult, an EMR-integrated safety net that asynchronously calls GPT-4o at key workflow stages, flags potential documentation and clinical decision errors through red/yellow/green indicators, requires acknowledgment of red alerts, and leaves final decisions to clinicians; the cluster-assigned quality-improvement study covered 39,849 visits, 106 clinicians, and 15 clinics from January 30 to April 18, 2025, with 108 independent blinded physicians scoring deidentified records from 5,666 visits. Compared with the non-AI group, the AI group had 31.8% fewer history-taking errors (NNT 11.3), 10.3% fewer examination errors, 16.0% fewer diagnostic errors (NNT 18.1), and 12.7% fewer treatment errors (NNT 13.9), implying approximately 22,102 fewer diagnostic errors and 28,880 fewer treatment errors annually at Penda's volume of 400,000 visits; GPT-4.1 and o3 grading yielded larger effects, including treatment-error reductions of 21.5% and 19.1%, respectively. Effects were stronger during active promotion after March 1 than during familiarization, and the AI group's initial red-flag rate fell from 45% to 35%, suggesting clinicians internalized feedback; patient-reported follow-up outcomes did not differ statistically (3.8% versus 4.3% reported no improvement), and none of 12 patient-safety reports identified harm directly caused by AI advice.

## Practical use

Presented as the first large-scale evaluation of a live LLM clinical decision-support deployment in real primary care, the report highlights the joint importance of model capability, workflow integration through asynchronous color-coded alerts, threshold tuning and localized prompts, and active promotion through peer coaching, monitoring the "left in red" metric, and incentives. Its study design, GEE and modified Poisson regression methods, implementation strategies, and agreement between LLM and physician grading offer references for deploying AI clinical decision support and scaling quality assessment.

## Evidence and limitations

This was a quality-improvement study rather than a randomized controlled trial, conducted within one digitally advanced, operationally mature healthcare system, limiting generalizability; physician interrater agreement was only fair (Fleiss' kappa approximately 0.22–0.29), and LLM grading may be affected by Goodhart's law. Approximately 60% of patient-reported outcomes were missing, making that analysis exploratory and not specifically powered, clinician survey response rates were 63% and 47%, and the early-2025 deployment used GPT-4o as available then, so results do not establish performance in other settings or with later versions.

[Source](https://cdn.openai.com/pdf/a794887b-5a77-4207-bb62-e52c900463f1/penda_paper.pdf)
