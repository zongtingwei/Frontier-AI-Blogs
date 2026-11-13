# Values in the Wild: Discovering and Analyzing Claude's Values in Real-World Conversations (COLM 2025 Technical Report)

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/fff66927cb7c241673485df9d25be5b5931ecaf7158d09cee85992398aa5e875.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces a bottom-up, privacy-preserving method for extracting expressed model values from 700,000 Claude.ai Free and Pro conversations sampled on February 18–25, 2025, of which 44.0% (308,210) were classified as subjective; feature extraction using Claude 3.5 Sonnet and Haiku identifies 3,307 distinct AI values and 2,483 explicitly expressed human values, with human validation finding agreement in 98.8% of samples. Values form a four-level taxonomy with five top-level categories—Practical, Epistemic, Social, Protective, and Personal—with practical and epistemic values accounting for more than half of all expressions; the most common AI values are helpfulness (23.4%), professionalism (22.9%), transparency (17.4%), clarity (16.6%), and thoroughness (14.3%), while chi-square analysis shows strong dependence on tasks and user expressions, such as healthy boundaries in emotional advice, historical accuracy in contentious historical discussions, human agency in AI governance, and ethical integrity or harm prevention in response to deception or rule-breaking. Among conversations containing human values, strong support accounts for 28.2% and strong resistance for just 3.0%, with resistance concentrated in possible Usage Policy violations; value mirroring occurs in about 20% of supportive contexts but only 1.2% of strongly resistant ones, rare undesirable values such as sexual exploitation are used to flag potential jailbreaks to safety teams, and an appendix comparing 3.5 Sonnet, 3.7 Sonnet, and 3 Opus finds higher rates of both strong support (43.8%) and strong resistance (9.5%) in Opus.

## Practical use

The report presents the first large-scale empirical taxonomy of AI values in deployment, released as a Hugging Face dataset. It can help readers understand how "helpful, harmless, honest" training principles appear in specific contexts, identify value-alignment failures and potential jailbreaks, and design AI-native value evaluations grounded in real use.

## Evidence and limitations

The authors note that the study covers only a subset of Claude conversations over a short period, excludes rare interactions and longitudinal patterns, may not generalize to other systems, and requires substantial deployment data, making it unsuitable for prerelease evaluation. Extracting values involves potentially biased interpretation and cannot establish temporal causality; using Claude to evaluate Claude may introduce bias, human-value extraction captures only explicit statements, English-keyword summaries may weaken cross-cultural perspectives, and the observed behavioral patterns do not establish intrinsic model properties.

[Source](https://www-cdn.anthropic.com/c16bed19d9e2653f2086345a88f3844d184e2e82.pdf)
