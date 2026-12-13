---
article_id: 7079b45c75c54f236e86
source_content_hash: 7e5ef088ccb4c8f69e2d88f45e52a4b4cc488cb88c29e9e81466011c1cf9a7e2
source_summary_hash: d8cd7e98ec00e2ad049ef30e4a6faa7c0227bca84143f06e87fa6ea76bb40955
generated_at: '2026-12-13T13:21:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In seven of the eight tasks, the discovered circuits significantly
  reduce both Toffoli
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:22:15+00:00'
  input_hash: ff8072182806d44a6a93f23a0637b0255831490aa451117b5d7cf83fb5cf5859
---

# Discovering State-of-the-Art Quantum Circuits with Large Language Models

This report presents an evolutionary search framework in which an LLM (via OpenEvolve with Claude Mythos 5) proposes candidate reversible circuit designs at a high-level Python interface, while an independent evaluator verifies correctness by simulating computational-basis trajectories under the kickmix circuit model and scores designs by a TQ cost (Toffoli count × peak qubit count). Across eight compilation tasks spanning numerical computation, chemistry, optimization, quantum simulation, and number theory, three design principles repeatedly emerged: conditional routing instead of controlled arithmetic, decoding branch history from register state rather than storing full history, and using allowed failure budgets to exclude rare expensive inputs. In seven of eight tasks the discovered circuits improve both Toffoli count and qubit count over baselines—for example, a Reed–Solomon DQI decoder drops from 5.1×10^6 to 4.4×10^5 Toffolis (12× TQ improvement) and an HHL rotation-angle task improves TQ by 32×—while the eighth task yielded a new divsteps-based reversible architecture for prime-field modular inversion at 4.0×10^6 Toffolis and 935 qubits.

## Practical use

Shows how evaluator-guided LLM search can go beyond local optimization of fixed circuits and discover new reversible algorithmic structures. The report's correctness testing framework (statistical guarantees for sampled trajectories, Eqs. 20–21), TQ cost model, MAP-Elites mechanism for retaining multiple trade-off solutions, and the three design principles serve as a direct methodological reference for reversible quantum arithmetic design and automated circuit search.

## Evidence and limitations

Results are logical-level Toffoli and qubit estimates based on theoretical compilation and simulation, not executed on real quantum hardware; the evaluator uses sampled testing rather than exhaustive verification for large input domains. The search is constrained by task interfaces, fixed computational-basis encodings, and the TQ objective (encoding-changing optimizations like coset representations are out of scope); several circuits allow ~10^-4 to 10^-6 failure probabilities and depend on specific input distributions; the authors include Anthropic-affiliated people and use Anthropic models, and resource comparisons depend on the chosen baseline parameter tuning.

[Source](https://arxiv.org/pdf/2610.22367)
