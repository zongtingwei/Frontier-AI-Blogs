---
article_id: 3f703ff65ec620e53df7
source_content_hash: d5a24afc659fa1be1feb0081825ead10b9093ac3a5ec8ece0ea29d7da141ce6b
source_summary_hash: fa58c9ab41f4400c24d486cbd3d38bb825e659dac5840e02f659bfd67648b083
generated_at: '2026-12-23T01:40:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5 optimized the cloning procedure to improve the efficiency by
  over 79x
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:44+00:00'
  input_hash: ed3eac8699b16929f12b55f40e92607109cdb02c1dd48caf884216b6ef6a6fd0
---

# Measuring AI's capability to accelerate biological research in the wet lab

OpenAI partnered with Red Queen Bio to evaluate GPT-5's ability to propose and iteratively refine wet-lab protocols in a controlled molecular cloning benchmark. Across fixed-prompt, no-human-intervention multi-round experiments, GPT-5 optimized HiFi/Gibson-based cloning, proposing a new mechanism called RAPF-HiFi (adding E. coli RecA and phage T4 gp32 proteins, a 2.6x improvement in the enzyme assembly step) and a T7 transformation protocol (centrifugal cell concentration at 4°C, over 30x improvement in final validation), yielding a combined 79x end-to-end efficiency gain, all confirmed by sequencing. A companion robotic system executed protocols from natural language, with the R8 protocol's relative improvement close to human results (2.13x vs 2.39x), though absolute clone counts were about one tenth of human levels.

## Practical use

Shows the limits and evaluation methodology of frontier models proposing new wet-lab protocols; the RAPF-HiFi mechanism and T7 transformation steps offer reference for cloning optimization; the evaluation framework (benign system, task scoping, fixed prompts) is a useful template for similar AI capability assessments.

## Evidence and limitations

Results come from OpenAI's own report and were validated only in their specific cloning system (GFP gene with pUC19 plasmid, NEB 10-beta competent cells), so they do not generalize. RAPF-HiFi is sensitive to competent-cell state and DNA handling and the authors do not expect it to replace HiFi/Gibson's simplicity and robustness; humans still performed manipulations and uploaded data; the blog notes biosecurity implications within its Preparedness Framework, and the mechanistic explanations are partly author hypotheses.

[Source](https://openai.com/index/accelerating-biological-research-in-the-wet-lab)
