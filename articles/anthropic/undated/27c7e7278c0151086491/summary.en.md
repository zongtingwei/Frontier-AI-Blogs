---
article_id: 27c7e7278c0151086491
source_content_hash: 6e0bc34f4b548acf742a483e71ff2e73853084775ba88e5dba7adee45a3d052d
source_summary_hash: 244f951c2899ae3805a1f8b1177f5d721c74a042fe069e8884994397649ef4d0
generated_at: '2026-11-13T15:31:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We identified 3,307 unique AI values and 2,483 human values
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: d04d369cecf0c0538ebb393ed044946220b0c1696fb8a8b973568ad6bb961236
---

# Values in the Wild: Discovering and Analyzing Claude's Values in Real-World Conversations (COLM 2025 Technical Report)

The report introduces a bottom-up, privacy-preserving method for extracting expressed model values from 700,000 Claude.ai Free and Pro conversations sampled on February 18–25, 2025, of which 44.0% (308,210) were classified as subjective; feature extraction using Claude 3.5 Sonnet and Haiku identifies 3,307 distinct AI values and 2,483 explicitly expressed human values, with human validation finding agreement in 98.8% of samples. Values form a four-level taxonomy with five top-level categories—Practical, Epistemic, Social, Protective, and Personal—with practical and epistemic values accounting for more than half of all expressions; the most common AI values are helpfulness (23.4%), professionalism (22.9%), transparency (17.4%), clarity (16.6%), and thoroughness (14.3%), while chi-square analysis shows strong dependence on tasks and user expressions, such as healthy boundaries in emotional advice, historical accuracy in contentious historical discussions, human agency in AI governance, and ethical integrity or harm prevention in response to deception or rule-breaking. Among conversations containing human values, strong support accounts for 28.2% and strong resistance for just 3.0%, with resistance concentrated in possible Usage Policy violations; value mirroring occurs in about 20% of supportive contexts but only 1.2% of strongly resistant ones, rare undesirable values such as sexual exploitation are used to flag potential jailbreaks to safety teams, and an appendix comparing 3.5 Sonnet, 3.7 Sonnet, and 3 Opus finds higher rates of both strong support (43.8%) and strong resistance (9.5%) in Opus.

## Practical use

The report presents the first large-scale empirical taxonomy of AI values in deployment, released as a Hugging Face dataset. It can help readers understand how "helpful, harmless, honest" training principles appear in specific contexts, identify value-alignment failures and potential jailbreaks, and design AI-native value evaluations grounded in real use.

## Evidence and limitations

The authors note that the study covers only a subset of Claude conversations over a short period, excludes rare interactions and longitudinal patterns, may not generalize to other systems, and requires substantial deployment data, making it unsuitable for prerelease evaluation. Extracting values involves potentially biased interpretation and cannot establish temporal causality; using Claude to evaluate Claude may introduce bias, human-value extraction captures only explicit statements, English-keyword summaries may weaken cross-cultural perspectives, and the observed behavioral patterns do not establish intrinsic model properties.

[Source](https://www-cdn.anthropic.com/c16bed19d9e2653f2086345a88f3844d184e2e82.pdf)
