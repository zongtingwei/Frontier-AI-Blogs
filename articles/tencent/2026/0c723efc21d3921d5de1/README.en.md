# CL-bench Life: Can Language Models Learn from Real-Life Context?

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/4089eb2eab7c5ca6405eea67c6a84099dd6daa25dd7acc8b88b79bc5b7bfbd52.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-29

CL-bench Life, built by Tencent Hunyuan with Fudan University, is a fully human-curated benchmark of 405 context-task pairs and 5,348 validation rubrics covering three context types: communication and social interaction (chats, meetings, community discussions), fragmented information and revisions (notes, public information, revision histories), and behavioral records (game logs, digital footprints, self-tracking data). Contexts are self-contained so models need no external retrieval; GPT-5.1 (high reasoning) serves as judge with binary rubrics requiring all rubrics to pass, and human spot-checks show over 90% evaluation accuracy. Among ten frontier models tested (reasoning mode, averaged over three runs), the best score was GPT-5.4 at 19.3% task resolution versus a 13.8% average; fragmented information was hardest, with self-tracking trajectories the hardest subtype (best only 10.4%). Reasoning generally helps but gains diminish with reasoning tokens, scores correlate only weakly with context length, "misusing context" is the dominant failure mode (over 76% for many models) with role confusion prominent in group chats, GPT-5.4 drops to 1.7% without context, and Pass@k saturates after k=8 while Pass^k falls steeply—indicating the bottleneck is in-context learning itself.

## Practical use

Useful for understanding frontier models' actual reasoning performance and failure modes on real-life contexts (group chats, personal profiles, behavioral logs); researchers can adopt its three-way context taxonomy, context-decoupled rubric design, judge consistency (Cohen's kappa 0.710–0.773), thresholds, and Pass@k/Pass^k methods when designing or choosing in-context learning evaluations.

## Evidence and limitations

Evaluation relies on GPT-5.1 as judge, which is costly, and smaller or open-source judges show bias; the benchmark covers text-only contexts with no multimodal data. Scores come from three runs via official APIs and depend on API version and reasoning tier; context construction details are not fully disclosed due to policy constraints, and results reflect model performance at the time of the report's evaluation, not a judgment of current product capabilities.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/CL-bench/main/clbench-life-paper.pdf)
