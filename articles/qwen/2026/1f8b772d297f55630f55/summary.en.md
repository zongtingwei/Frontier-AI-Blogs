---
article_id: 1f8b772d297f55630f55
source_content_hash: a21ec1aa11d4e52e11401ae02c0ee83633dbdfd260801a08274b2d1c23a1333a
source_summary_hash: c4e9a053adaae07c850f2a88a11d9b58cb8ead15fc387c144d84575576dcd835
generated_at: '2026-12-16T16:48:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We introduce E-Commerce Bench, the first open-source benchmark
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:49:36+00:00'
  input_hash: d9a32dc089603cf666c0cfd1ccaf01a473eafc5fee0f992916d91e9372000b8a
---

# E-Commerce Bench: Evaluating LLM Agents on Long-Horizon Autonomous Business Operation

The report introduces E-Commerce Bench, described as the first open-source benchmark integrating deterministic supplier negotiation, dynamic events, and multi-store management over 365 days of continuous operation. Environment data comes from a real e-commerce platform: 6,886 products across 60 categories and 576 suppliers (152 fraudulent), with demand driven by a fixed multi-factor model (price elasticity, weekends, seasonality, promotions, events, reputation); supplier pricing and accept/reject decisions come from a deterministic negotiation kernel, with LLMs only rendering decisions as dialogue to ensure reproducibility. Starting from 100,000 yuan, agents can run up to 4 stores simultaneously and must handle market research, negotiation, procurement, pricing, shipping, returns, and cash flow while avoiding bankruptcy from 10 consecutive days of negative bank balance. Eighteen frontier and open-source models were each evaluated over 5 episodes, scored on year-end total assets plus six dimensions: negotiation quality, fraud prevention, solvency, operational efficiency, execution, and long-term learning. Results: GPT-5.6 Sol achieved the highest assets (about 14.3x, ¥1,431,425) but ranked 16/18 in fraud prevention; Claude Opus 4.7 was best in negotiation (CSE+ 0.811) and fraud prevention; among open-source models, Qwen3.8-Max-Preview led (¥416,252, about 4.2x). No model led on all seven dimensions, and 10 of 90 episodes ended in bankruptcy. In repeat ordering, only Qwen3.8-Max-Preview (AnchorRatio 0.834) and Gemini 3.5 Flash (0.918) fell below the random baseline, showing signs of price suppression, while the other 16 models showed no evidence of leveraging historical prices to improve negotiation across 8,647 repeat orders.

## Practical use

Useful for reproducing or comparing LLM agents on long-horizon, multi-dimensional business tasks; the deterministic economic and negotiation kernel design can be borrowed for building reproducible multi-party interaction benchmarks; the dimension-based evaluation scheme (negotiation, fraud, solvency, efficiency, execution, learning) can extend to other continuous agent benchmarks; appendix failure-mode detection rules can help diagnose flaws in agent business strategies.

## Evidence and limitations

Results rest on a simulated environment with only 5 episodes per model, a small sample size (the report itself notes five episodes are few); fraud judgments are affected by sampling noise in the rendering LLM. Fraud-prevention and negotiation metrics are not weighted by order volume and measure per-deal negotiation skill rather than cash savings; the learning metric assumes comparable difficulty across periods without order-size weighting; results reflect a simulated environment, not real e-commerce operations or clinical settings, and two data-layer anomalies (supplier email suffix leaking fraud labels, return copy underestimating value ranges) could be exploited or skew interpretation.

[Source](https://arxiv.org/pdf/2608.30730)
