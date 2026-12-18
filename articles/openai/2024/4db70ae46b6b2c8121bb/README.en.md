# Paradigm: Using GPT-4 to Parse Medical Records to Accelerate Clinical Trial Enrollment

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-06

Healthcare company Paradigm previously used case-by-case, purpose-built ML/NLP models to extract data from medical records for matching patients to clinical trials, but the process was slow and burdensome. After switching to GPT-4, evaluation on an expert-annotated golden dataset showed at least a 10% accuracy improvement on a blended precision/recall metric over their prior state-of-the-art ML models, and about a 90% reduction in expert physician time needed for model validation. The system supports multimodal input, long context, and HIPAA compliance, and the blog states the platform could assess hundreds of patients per minute, compared with nurse coordinators manually reviewing roughly 50 patients per day.

## Practical use

Shows an engineering path for replacing individually built specialized medical ML models with GPT-4, including the evaluation method (expert-annotated dataset), changes in accuracy and manual verification time, and selection considerations such as API integration and compliance support—useful as a reference for selecting and evaluating medical text extraction systems.

## Evidence and limitations

The accuracy gains and efficiency figures are Paradigm's self-reported estimates and are not independently verified; the blog explicitly says fairness benefits for screening underserved patients are still being validated; the hundreds-of-patients-per-minute figure is a potential capability, not an achieved result; and the blog is an OpenAI-published case study.

[Source](https://openai.com/index/paradigm)
