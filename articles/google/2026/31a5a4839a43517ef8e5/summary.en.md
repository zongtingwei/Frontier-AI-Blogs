---
article_id: 31a5a4839a43517ef8e5
source_content_hash: ebd107b671ec04dcd7627d3024020787be79666c0bfc313cafcf91bdf88e748c
source_summary_hash: 82cd09eb8ccfcb8a6c1d3dda8f5b5f9874eb909ac54a8d4f95f6383e3910ec2a
generated_at: '2026-11-16T12:48:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: computer use is now integrated natively in the main Gemini Flash model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:03+00:00'
  input_hash: 8c59b8ca84d51e1d6743f85864290cf25ee3430726ca208498bfa2f77327df31
---

# Introducing Computer Use in Gemini 3.5 Flash

The blog announces that computer use, previously a standalone Gemini 2.5 model, is now a built-in tool in Gemini 3.5 Flash, letting developers build agents that see, reason, and act across browser, mobile, and desktop environments for long-horizon enterprise automation such as continuous software testing. Mitigations include targeted adversarial training against prompt injection and two optional enterprise safeguards: requiring user confirmation for sensitive/irreversible actions, and auto-stopping tasks when indirect prompt injection is detected. It was available via the Gemini API and Gemini Enterprise Agent Platform, with a Browserbase demo and a reference implementation.

## Practical use

Gives developers building browser/desktop automation agents concrete API entry points, safety best-practice documentation, and open-source reference implementation links.

## Evidence and limitations

The post provides no specific OSWorld or other benchmark scores; safeguards are vendor-supplied mitigations, and Google still recommends combining them with sandboxing, human-in-the-loop verification, and access controls.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3-5-flash)
