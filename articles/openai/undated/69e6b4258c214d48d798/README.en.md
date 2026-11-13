# HealthBench Professional: A Technical Report on Evaluating Large Language Models Using Real Clinician Chats

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/6fb95bee7caa319432c3349c22355c72aa979edbf011af582790658bb64e56e7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

HealthBench Professional is an open benchmark using physician-written rubrics to evaluate models on real clinician tasks in ChatGPT across care consultation, writing and documentation, and medical research; its 525 final examples were selected from 15,079 candidate conversations from physicians testing ChatGPT for Clinicians through three stages of physician review and adjudication involving at least three physicians per example, with roughly one-third drawn from adversarial red teaming and difficulty-stratified sampling giving difficult examples about 3.5 times the weight, or about 8 times for difficult good-faith tasks. Scoring uses GPT-5.4 at low reasoning effort with an answer-length adjustment of approximately 0.0147 points per 500 characters, and each example includes a reference answer written by a specialty-matched physician with internet access and no time limit. GPT-5.4 in ChatGPT for Clinicians scored 59.0 overall, above the physician baseline of 43.7 (p=3.7×10⁻¹⁰) and base GPT-5.4 at 48.1 (p=1.3×10⁻⁷), with the largest advantages in writing and documentation (64.1 versus 32.1 for physicians) and difficult red-team examples (55.8 versus 30.0 for physicians and 26.2 for GPT-5.4); higher reasoning effort improved scores by about 3.3 points on average, with GPT-5.4 gaining 5.6–7.3 points from low to xhigh.

## Practical use

The report explains benchmark construction, three-stage physician review, difficulty-stratified sampling, length-adjusted scoring, and comparisons between frontier models and physician baselines, providing a reference for reproducing or extending health-related evaluations. It also supplies a dataset download location, field definitions, and an anticontamination canary string.

## Evidence and limitations

Difficult examples are heavily oversampled, with difficulty assessed primarily against OpenAI models, especially GPT-5.4, so absolute scores do not represent routine-use performance rates; the data source and sampling may favor OpenAI models over other vendors, and the benchmark excludes EHR-integrated workflows and institution-specific constraints. These are model-evaluation results rather than clinical-outcome evidence and establish no direct causal relationship with clinical effectiveness; the report recommends institution-specific predeployment evaluation and postdeployment monitoring.

[Source](https://cdn.openai.com/dd128428-0184-4e25-b155-3a7686c7d744/HealthBench-Professional.pdf)
