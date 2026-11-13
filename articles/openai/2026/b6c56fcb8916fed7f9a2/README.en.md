# Case Study: Agentic Calibration of Superconducting Qubits—An MIT EQuS and OpenAI Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/e571194e475d3f1420100574c708c1b7085cba908bc6ddd2471ed5bbe4ae7af1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-04

The report describes a collaboration between MIT's Engineering Quantum Systems group, EQuS, and OpenAI in which a general-purpose agent powered by GPT-5.6 Sol at the Ultra reasoning setting used the Codex app and a custom Jupyter MCP connection to laboratory orchestration software to control live hardware in a dilution refrigerator and perform end-to-end measurements on a previously unmeasured six-qubit chip containing four fixed-frequency and two tunable-frequency qubits. The agent located all six resonators at approximately 7.29–7.75 GHz, established readout powers, and completed 40 target measurements on fixed-frequency qubits with only four human interventions; the first qubit had T1 of 32.1±1.8 μs, T2 of approximately 59–60 μs, and an effective temperature of approximately 53 mK, while low signal-to-noise ratios in tunable-qubit measurements required more researcher guidance. Without prompting, the agent monitored an automated coherence-scanning loop overnight for 12 hours and approximately 200 measurements, but the report finds that although it performed well at high signal-to-noise ratios, it lacked experimental intuition and took longer, with multi-qubit coupling calibration and long-term drift diagnosis remaining open challenges.

## Practical use

The study presents a complete workflow and failure modes for using a general-purpose agent to calibrate qubits on real laboratory hardware. Its detailed measurement-skill design—template code, prerequisite calibrations, common physical causes of failure, and example plots of successes and failures—offers reusable guidance for laboratory-agent systems and helps researchers assess where agentic calibration is practical.

## Evidence and limitations

This early demonstration used one simple benchmark chip and a small number of runs with standard measurements that are substantially easier than calibrating novel multi-qubit experiments. The agent sometimes made incorrect judgments, such as accepting low-visibility fits, took longer than experienced researchers, and faced a serial physical-data-acquisition bottleneck; the report does not claim parity with or superiority to human experts.

[Source](https://cdn.openai.com/pdf/case-study-agentic-calibration-of-superconducting-qubits.pdf)
