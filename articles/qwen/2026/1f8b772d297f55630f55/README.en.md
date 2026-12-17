# E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Operation

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/9346945b62a43a4cc4f83e653a85bb0f649f9d6967e57bdb3ffca44ce62acd82.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-01

The report introduces E-Commerce Bench, described as the first open-source benchmark integrating deterministic supplier negotiation, dynamic events, and multi-store management over 365 days of continuous operation. Environment data comes from a real e-commerce platform: 6,886 products across 60 categories and 576 suppliers (152 fraudulent), with demand driven by a fixed multi-factor model (price elasticity, weekends, seasonality, promotions, events, reputation); supplier pricing and accept/reject decisions come from a deterministic negotiation kernel, with LLMs only rendering decisions as dialogue to ensure reproducibility. Starting from 100,000 yuan, agents can run up to 4 stores simultaneously and must handle market research, negotiation, procurement, pricing, shipping, returns, and cash flow while avoiding bankruptcy from 10 consecutive days of negative bank balance. Eighteen frontier and open-source models were each evaluated over 5 episodes, scored on year-end total assets plus six dimensions: negotiation quality, fraud prevention, solvency, operational efficiency, execution, and long-term learning. Results: GPT-5.6 Sol achieved the highest assets (about 14.3x, ¥1,431,425) but ranked 16/18 in fraud prevention; Claude Opus 4.7 was best in negotiation (CSE+ 0.811) and fraud prevention; among open-source models, Qwen3.8-Max-Preview led (¥416,252, about 4.2x). No model led on all seven dimensions, and 10 of 90 episodes ended in bankruptcy. In repeat ordering, only Qwen3.8-Max-Preview (AnchorRatio 0.834) and Gemini 3.5 Flash (0.918) fell below the random baseline, showing signs of price suppression, while the other 16 models showed no evidence of leveraging historical prices to improve negotiation across 8,647 repeat orders.

## Practical use

Useful for reproducing or comparing LLM agents on long-horizon, multi-dimensional business tasks; the deterministic economic and negotiation kernel design can be borrowed for building reproducible multi-party interaction benchmarks; the dimension-based evaluation scheme (negotiation, fraud, solvency, efficiency, execution, learning) can extend to other continuous agent benchmarks; appendix failure-mode detection rules can help diagnose flaws in agent business strategies.

## Evidence and limitations

Results rest on a simulated environment with only 5 episodes per model, a small sample size (the report itself notes five episodes are few); fraud judgments are affected by sampling noise in the rendering LLM. Fraud-prevention and negotiation metrics are not weighted by order volume and measure per-deal negotiation skill rather than cash savings; the learning metric assumes comparable difficulty across periods without order-size weighting; results reflect a simulated environment, not real e-commerce operations or clinical settings, and two data-layer anomalies (supplier email suffix leaking fraud labels, return copy underestimating value ranges) could be exploited or skew interpretation.

[Source](https://arxiv.org/pdf/2608.30730)
