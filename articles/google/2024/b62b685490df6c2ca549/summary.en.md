---
article_id: b62b685490df6c2ca549
source_content_hash: 8381caa3d0b8e3d7df9b798e063f6eef22470cc4d6aa2afc69c6149d91c82aa4
source_summary_hash: 7c0605c92adce34c507a1d40f9d2fcdf698b35fc98fc43124a004c2f3a2ca0f9
generated_at: '2026-11-16T15:50:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we introduce Med-Gemini, a family of highly capable multimodal models
  that are specialized in medicine
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 310d8d5a7b2fc5a71a62caa34ae84d199f586d3463ddc97113d1590c862fe863
---

# Capabilities of Gemini Models in Medicine

The report introduces Med-Gemini, a family of medical multimodal models fine-tuned from Gemini 1.0/1.5, including Med-Gemini-L 1.0 (self-training with web search and uncertainty-based iterative search at inference), Med-Gemini-M 1.0/1.5 (multimodal fine-tuning), and Med-Gemini-S 1.0 (a custom encoder for raw 12-lead ECGs). Evaluated on 14 medical benchmarks across 25 tasks, it achieved new state-of-the-art results on 10: 91.1% on MedQA (USMLE), exceeding Med-PaLM 2 by about 4.6%, and an average relative improvement of 44.5% over GPT-4V on 7 multimodal benchmarks; on long-context tasks (long-EHR needle-in-a-haystack retrieval, medical video QA) it reached or neared state of the art using only in-context learning. Expert re-annotation found roughly 7.4% of MedQA questions had missing information, labeling errors, or ambiguity, and accuracy rose to about 91.8% after filtering; in tasks like clinic summaries and referral letters, clinical reviewers judged model outputs mostly better than or comparable to human experts, while multimodal diagnostic dialogue was only a qualitative demonstration.

## Practical use

Details concrete fine-tuning approaches for medical LLMs (self-training with search integration, uncertainty-guided retrieval, specialized signal encoders, long-context chain-of-thought) with quantitative benchmark results; the MedQA re-annotation method can be used to assess data quality in medical benchmarks; long-EHR and surgical video tasks show in-context learning applications without fine-tuning.

## Evidence and limitations

Results come from Google-reported benchmark evaluations and expert preference comparisons, not clinical controlled trials; multimodal dialogue and surgical video uses are qualitative examples, and the report states real-world deployment requires further validation. GeneTuring had some modules at 0% accuracy, long-EHR retrieval precision (0.77) was below a heuristic baseline (0.85), CVS evaluation was below a supervised ResNet3D baseline, and model code and weights are not open-sourced.

[Source](https://arxiv.org/pdf/2404.18416)
