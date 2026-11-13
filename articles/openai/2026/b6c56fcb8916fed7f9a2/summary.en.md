---
article_id: b6c56fcb8916fed7f9a2
source_content_hash: a515ce45d23416d3cb68e5414cb15adfa9bc2ec7ebf991be23e5edd079e9d8da
source_summary_hash: b190ad4d493169b05dba7cfee9a99b11ef013f6ff8ffa497cac47b204b8c9dd7
generated_at: '2026-11-13T15:23:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: to conduct superconducting-qubit measurements end to end, controlling
  live laboratory hardware, interpreting the resulting data
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: c661c6ec58628aa3084a11a3c0a19081ce5a91ff5c91a112fe9a0dd5891e5fa1
---

# Case Study: Agentic Calibration of Superconducting Qubits—An MIT EQuS and OpenAI Technical Report

The report describes a collaboration between MIT's Engineering Quantum Systems group, EQuS, and OpenAI in which a general-purpose agent powered by GPT-5.6 Sol at the Ultra reasoning setting used the Codex app and a custom Jupyter MCP connection to laboratory orchestration software to control live hardware in a dilution refrigerator and perform end-to-end measurements on a previously unmeasured six-qubit chip containing four fixed-frequency and two tunable-frequency qubits. The agent located all six resonators at approximately 7.29–7.75 GHz, established readout powers, and completed 40 target measurements on fixed-frequency qubits with only four human interventions; the first qubit had T1 of 32.1±1.8 μs, T2 of approximately 59–60 μs, and an effective temperature of approximately 53 mK, while low signal-to-noise ratios in tunable-qubit measurements required more researcher guidance. Without prompting, the agent monitored an automated coherence-scanning loop overnight for 12 hours and approximately 200 measurements, but the report finds that although it performed well at high signal-to-noise ratios, it lacked experimental intuition and took longer, with multi-qubit coupling calibration and long-term drift diagnosis remaining open challenges.

## Practical use

The study presents a complete workflow and failure modes for using a general-purpose agent to calibrate qubits on real laboratory hardware. Its detailed measurement-skill design—template code, prerequisite calibrations, common physical causes of failure, and example plots of successes and failures—offers reusable guidance for laboratory-agent systems and helps researchers assess where agentic calibration is practical.

## Evidence and limitations

This early demonstration used one simple benchmark chip and a small number of runs with standard measurements that are substantially easier than calibrating novel multi-qubit experiments. The agent sometimes made incorrect judgments, such as accepting low-visibility fits, took longer than experienced researchers, and faced a serial physical-data-acquisition bottleneck; the report does not claim parity with or superiority to human experts.

[Source](https://cdn.openai.com/pdf/case-study-agentic-calibration-of-superconducting-qubits.pdf)
