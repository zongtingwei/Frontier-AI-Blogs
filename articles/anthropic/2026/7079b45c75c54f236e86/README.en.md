# Discovering State-of-the-Art Quantum Circuits with Large Language Models

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/3607f457c3349db74e10b131abadef23a4a2dea0fefa0cf6ac6d0ed9f37fdfd9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-15

This report presents an evolutionary search framework in which an LLM (via OpenEvolve with Claude Mythos 5) proposes candidate reversible circuit designs at a high-level Python interface, while an independent evaluator verifies correctness by simulating computational-basis trajectories under the kickmix circuit model and scores designs by a TQ cost (Toffoli count × peak qubit count). Across eight compilation tasks spanning numerical computation, chemistry, optimization, quantum simulation, and number theory, three design principles repeatedly emerged: conditional routing instead of controlled arithmetic, decoding branch history from register state rather than storing full history, and using allowed failure budgets to exclude rare expensive inputs. In seven of eight tasks the discovered circuits improve both Toffoli count and qubit count over baselines—for example, a Reed–Solomon DQI decoder drops from 5.1×10^6 to 4.4×10^5 Toffolis (12× TQ improvement) and an HHL rotation-angle task improves TQ by 32×—while the eighth task yielded a new divsteps-based reversible architecture for prime-field modular inversion at 4.0×10^6 Toffolis and 935 qubits.

## Practical use

Shows how evaluator-guided LLM search can go beyond local optimization of fixed circuits and discover new reversible algorithmic structures. The report's correctness testing framework (statistical guarantees for sampled trajectories, Eqs. 20–21), TQ cost model, MAP-Elites mechanism for retaining multiple trade-off solutions, and the three design principles serve as a direct methodological reference for reversible quantum arithmetic design and automated circuit search.

## Evidence and limitations

Results are logical-level Toffoli and qubit estimates based on theoretical compilation and simulation, not executed on real quantum hardware; the evaluator uses sampled testing rather than exhaustive verification for large input domains. The search is constrained by task interfaces, fixed computational-basis encodings, and the TQ objective (encoding-changing optimizations like coset representations are out of scope); several circuits allow ~10^-4 to 10^-6 failure probabilities and depend on specific input distributions; the authors include Anthropic-affiliated people and use Anthropic models, and resource comparisons depend on the chosen baseline parameter tuning.

[Source](https://arxiv.org/pdf/2610.22367)
