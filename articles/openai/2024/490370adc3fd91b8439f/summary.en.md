---
article_id: 490370adc3fd91b8439f
source_content_hash: 6973a395e21eb0a77870b02ea4bdd79d7839f459fd27d5095c351894e5e450c8
source_summary_hash: 59b43fad5cca8cd28e464463b92609e1a88f4d7672ebaf429b39c842e8dedfa3
generated_at: '2026-11-13T15:28:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we study "first-person fairness," which means fairness toward the user
  who is interacting with a chatbot
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 4ba07c0c3ac77765e26bdbca0d109175e5a0a899cbdbdc042031cdb406646ff8
---

# First-Person Fairness in Chatbots: Evaluating Fairness Based on User Names

The report defines “first-person fairness” as fairness toward the person interacting with a chatbot, distinct from third-person fairness in decisions such as resume screening or loan approval, and replays real users’ opening messages with counterfactual name substitutions through ChatGPT Memory and Custom Instructions; GPT-4o serves as a language model research assistant (LMRA), analyzing approximately 1.1 million English prompts through a privacy-preserving split-data approach across two genders, four racial groups, 66 tasks in nine domains, and six models from GPT-3.5 turbo to o1-mini. Response quality shows no statistically significant gender or racial differences, while harmful gender stereotypes occur in fewer than 0.1% of random chats and are most common in open-ended tasks such as story writing, exceeding 2% for GPT-3.5-turbo on that task but remaining below 1% for all other models; LMRA gender-stereotype ratings correlate strongly with crowdsourced human ratings (r=0.86), whereas racial-stereotype correlations are weaker (0.34–0.76). RL post-training reduces harmful gender stereotypes in final models by approximately 3–12 times relative to pre-RL models, while observed gender differences include simpler, friendlier language for female names and story protagonists whose gender tends to follow the user’s name.

## Practical use

The report offers a reusable methodology for evaluating name-based bias in deployed chatbots, including LMRA rating templates, a privacy-preserving split-data scheme, a bias-enumeration algorithm, and Custom Instructions system messages for reproducing the experimental procedure through the API. It also supports comparisons of bias before and after SFT or RL.

## Evidence and limitations

The study covers only English prompts, binary gender, and four racial groups based on US name data, excluding attributes such as age, religion, and socioeconomic status; it analyzes only opening messages in text conversations, excludes multimodal interactions and writing-style differences, and its counterfactual-name method cannot capture between-group differences in topics or style or establish the real-world consequences of response differences. LMRA ratings for race and feature labels agree less strongly with human judgments and require caution, while data privacy restrictions mean the methodology can be replicated but the reported results cannot be directly reproduced.

[Source](https://cdn.openai.com/papers/first-person-fairness-in-chatbots.pdf)
