---
article_id: 4db70ae46b6b2c8121bb
source_content_hash: e0e4bf4acec3c7d0f33db5dc699bfcd71e73c599eada801f74001a1210e4d7dd
source_summary_hash: 2b7dcf764912eaa9ef256fedf39be5a2539beaa4a165ed32b9b76b829b78c581
generated_at: '2026-12-18T02:48:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT-4 was at least 10% more accurate than state-of-the-art ML models
  on a blended precision/recall metric
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:43+00:00'
  input_hash: c8d0e8ac1254728d9e75b83318bbf4e0b5aa5ae0fc680bc92c8940606c4cfc5b
---

# Paradigm: Using GPT-4 to Parse Medical Records to Accelerate Clinical Trial Enrollment

Healthcare company Paradigm previously used case-by-case, purpose-built ML/NLP models to extract data from medical records for matching patients to clinical trials, but the process was slow and burdensome. After switching to GPT-4, evaluation on an expert-annotated golden dataset showed at least a 10% accuracy improvement on a blended precision/recall metric over their prior state-of-the-art ML models, and about a 90% reduction in expert physician time needed for model validation. The system supports multimodal input, long context, and HIPAA compliance, and the blog states the platform could assess hundreds of patients per minute, compared with nurse coordinators manually reviewing roughly 50 patients per day.

## Practical use

Shows an engineering path for replacing individually built specialized medical ML models with GPT-4, including the evaluation method (expert-annotated dataset), changes in accuracy and manual verification time, and selection considerations such as API integration and compliance support—useful as a reference for selecting and evaluating medical text extraction systems.

## Evidence and limitations

The accuracy gains and efficiency figures are Paradigm's self-reported estimates and are not independently verified; the blog explicitly says fairness benefits for screening underserved patients are still being validated; the hundreds-of-patients-per-minute figure is a potential capability, not an achieved result; and the blog is an OpenAI-published case study.

[Source](https://openai.com/index/paradigm)
