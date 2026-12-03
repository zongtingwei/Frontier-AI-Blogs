# Expanding Dots to ChatGPT Plus System Card: Safety Evaluation of the Dots Agent Rollout

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/cf23dcaee79e7707ff921b5072578a48462e587389a3eed08c02ff63195abc7a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-02

OpenAI is extending dots—persistent agents, each with a cloud computer and browser that can handle recurring tasks across ChatGPT, SMS, email, and Slack and delegate to sub-agents—to ChatGPT Plus users, primarily powered by GPT-6.2 Sol. In alignment testing across roughly 120 real consumer scenarios (shopping, reservations, childcare arrangements, messaging, email, browsing), GPT-6.2 Sol had the fewest high-severity improper action rollouts among tested models; in deliberately adversarial workplace evaluations (messaging, email, browsing, project management, sales), its high-severity improper action rate was 0.41%, better than GPT-6 Astra and slightly worse than GPT-6.1 Terra. On agentic safe completions, GPT-6.2 Sol scored 100% in emotional dependence, mental health, and self-harm categories, 96.2% for eating disorders, 93.5% for violent improper actions (improved from 77.1% after an instruction update), and 83.9% for non-violent improper actions. The report also describes existing system-level safeguards including misalignment monitoring, Auto-review, confirmation policies, and psychological safety protections.

## Practical use

Shows the concrete safety evaluation design (consumer and workplace tasks, adversarial assessments, agentic safe completions) used for extending dots to ChatGPT Plus, plus quantified performance of GPT-6.2 Sol relative to other models—useful for comparing agent-product safety evaluation methods and confirmation-policy practices.

## Evidence and limitations

Results rely on OpenAI's own evaluations and self-reported data; high-severity improper action rates rose in adversarial assessments, and the company states these do not represent production performance. The 93.5% violent improper action score came after an instruction update that other models were not tested with, so cross-model comparisons are not fully equivalent; biochemistry (High) and cybersecurity (Critical) capability ratings only reference the GPT-6.2 Sol system card without elaboration here, and model names like GPT-6.2 Sol are as stated in the report, not necessarily real released products.

[Source](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/expanding-dots-to-chatgpt-plus.pdf)
