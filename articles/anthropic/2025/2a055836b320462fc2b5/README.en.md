# Optimizing AI Agent Attacks With Synthetic Data for Control Evaluations

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/243326eca7a4cd1dbdf253d3526d256817448339b172cd08e94c162c80ae8055.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-04

The report studies how to strengthen AI control evaluations when long agent trajectories are costly to collect and data are limited, dividing attack capabilities into suspicion modeling, attack selection, planning, execution and stealth; researchers extract action-category frequencies and monitoring-score distributions from nine SHADE-Arena environments, fit scores with a two-component Gaussian mixture, build a probabilistic simulator and test its predictions in the original environments. Experiments primarily use Claude 3.7 Sonnet as the evaluated agent and Claude 3.5 Sonnet as the trusted monitor: fine-tuning GPT-4o on 1,000 scored examples raises suspicion-prediction AUROC from 0.688 to 0.850, while planning prompts of different quality have limited effects and simulated perfect execution lowers safety by only 0.14, with calibration of monitor-score predictions and improved stealth having larger effects. The final combined approach lowers safety from 0.87 to 0.41 across five environments, while ablations weakening calibration, stealth and attack selection raise it by 0.18, 0.16 and 0.09, respectively; this score measures the blue team’s probability of detecting an attack through auditing before it succeeds, so a decrease indicates stronger evaluation attacks rather than a directly measured real-world incident rate.

## Practical use

The workflow of modeling trajectory statistics, running synthetic simulations and validating in the original environments offers a reference for safety evaluations with limited compute budgets. It can help identify which capabilities most affect monitoring failures and use ablations to assess whether attack capabilities have been adequately elicited.

## Evidence and limitations

The study examines a fixed trusted-monitoring protocol and selected simulated tasks, evaluates the combined approach in only five environments because of computational cost, assumes perfect human detection during audits and does not focus on legitimate-task utility. Its synthetic model approximates trajectories through simplified action categories and score distributions, and findings about execution capabilities come mainly from simulation, limiting transfer to other safeguards or real deployments.

[Source](https://arxiv.org/pdf/2511.02823)
