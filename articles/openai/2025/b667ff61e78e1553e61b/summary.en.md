---
article_id: b667ff61e78e1553e61b
source_content_hash: acdf85fd6fc921f887ad59faf8077495937a5dda3d4e2898d7758fa23f839854
source_summary_hash: 42b1df1bcb742cefc323ee16c5a00213c171f290e7b66af68e280a15e03c9668
generated_at: '2026-11-13T15:27:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Deep research is powered by an early version of OpenAI o3 that is
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: ffd54c6e8245947ea71474a1a9b0820b7ab1ed2d5bb0c6d1569ad0d67c487641
---

# Deep Research System Card: Capabilities, Safety Evaluations, and Preparedness Risk Assessment

Deep Research is an agent capability powered by an early o3 version optimized for web browsing, using reinforcement learning on a research-focused browsing dataset to learn searching, clicking, scrolling, and interpreting web text, images, PDFs, and other files, alongside sandboxed Python analysis, to produce cited synthesis reports. Before release, OpenAI conducted external red-teaming, privacy and prohibited-content evaluations, and Preparedness assessments; mitigations reduced prompt-injection attack success to 0%–2.63%, prohibited-content and privacy performance was better than or close to o1's, and PersonQA accuracy and hallucination rates were 0.86 and 0.13. The model received Medium ratings in all four Preparedness categories—cybersecurity, CBRN, persuasion, and model autonomy—and was the first model rated Medium for cybersecurity, completing 47% of professional-level CTF challenges without browsing, scoring 68% on SWE-bench Verified, and solving 53% of SWE-Lancer IC SWE tasks for $87,708 in benchmark earnings; the report warns that browsing can contaminate evaluations, notes that CTF success fell after contaminated trajectories were filtered, and treats results as capability lower bounds.

## Practical use

The card explains the training of OpenAI's first browsing-agent model, measured prompt-injection defenses, and the methods and boundaries of its four-category Preparedness assessment. It provides a reference for designing agent safety evaluations and studying benchmark contamination.

## Evidence and limitations

These are OpenAI's self-reported evaluations dated February 25, 2025, and public benchmarks such as CTF tasks are vulnerable to browsing contamination, with the company treating measured results as capability lower bounds. Biological, nuclear, and autonomy risk judgments depend on internally constructed questions and subjective expert assessments and cannot be equated with conclusions about real-world capabilities or safety.

[Source](https://cdn.openai.com/deep-research-system-card.pdf)
