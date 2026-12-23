# Measuring AI's capability to accelerate biological research in the wet lab

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-16

OpenAI partnered with Red Queen Bio to evaluate GPT-5's ability to propose and iteratively refine wet-lab protocols in a controlled molecular cloning benchmark. Across fixed-prompt, no-human-intervention multi-round experiments, GPT-5 optimized HiFi/Gibson-based cloning, proposing a new mechanism called RAPF-HiFi (adding E. coli RecA and phage T4 gp32 proteins, a 2.6x improvement in the enzyme assembly step) and a T7 transformation protocol (centrifugal cell concentration at 4°C, over 30x improvement in final validation), yielding a combined 79x end-to-end efficiency gain, all confirmed by sequencing. A companion robotic system executed protocols from natural language, with the R8 protocol's relative improvement close to human results (2.13x vs 2.39x), though absolute clone counts were about one tenth of human levels.

## Practical use

Shows the limits and evaluation methodology of frontier models proposing new wet-lab protocols; the RAPF-HiFi mechanism and T7 transformation steps offer reference for cloning optimization; the evaluation framework (benign system, task scoping, fixed prompts) is a useful template for similar AI capability assessments.

## Evidence and limitations

Results come from OpenAI's own report and were validated only in their specific cloning system (GFP gene with pUC19 plasmid, NEB 10-beta competent cells), so they do not generalize. RAPF-HiFi is sensitive to competent-cell state and DNA handling and the authors do not expect it to replace HiFi/Gibson's simplicity and robustness; humans still performed manipulations and uploaded data; the blog notes biosecurity implications within its Preparedness Framework, and the mechanistic explanations are partly author hypotheses.

[Source](https://openai.com/index/accelerating-biological-research-in-the-wet-lab)
