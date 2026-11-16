# Capabilities of Gemini Models in Medicine

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/33b2ffc0c3ebb225512c0bce51822acfd47068edebb5795d8293c7b208ab2076.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-04-29

The report introduces Med-Gemini, a family of medical multimodal models fine-tuned from Gemini 1.0/1.5, including Med-Gemini-L 1.0 (self-training with web search and uncertainty-based iterative search at inference), Med-Gemini-M 1.0/1.5 (multimodal fine-tuning), and Med-Gemini-S 1.0 (a custom encoder for raw 12-lead ECGs). Evaluated on 14 medical benchmarks across 25 tasks, it achieved new state-of-the-art results on 10: 91.1% on MedQA (USMLE), exceeding Med-PaLM 2 by about 4.6%, and an average relative improvement of 44.5% over GPT-4V on 7 multimodal benchmarks; on long-context tasks (long-EHR needle-in-a-haystack retrieval, medical video QA) it reached or neared state of the art using only in-context learning. Expert re-annotation found roughly 7.4% of MedQA questions had missing information, labeling errors, or ambiguity, and accuracy rose to about 91.8% after filtering; in tasks like clinic summaries and referral letters, clinical reviewers judged model outputs mostly better than or comparable to human experts, while multimodal diagnostic dialogue was only a qualitative demonstration.

## Practical use

Details concrete fine-tuning approaches for medical LLMs (self-training with search integration, uncertainty-guided retrieval, specialized signal encoders, long-context chain-of-thought) with quantitative benchmark results; the MedQA re-annotation method can be used to assess data quality in medical benchmarks; long-EHR and surgical video tasks show in-context learning applications without fine-tuning.

## Evidence and limitations

Results come from Google-reported benchmark evaluations and expert preference comparisons, not clinical controlled trials; multimodal dialogue and surgical video uses are qualitative examples, and the report states real-world deployment requires further validation. GeneTuring had some modules at 0% accuracy, long-EHR retrieval precision (0.77) was below a heuristic baseline (0.85), CVS evaluation was below a supervised ResNet3D baseline, and model code and weights are not open-sourced.

[Source](https://arxiv.org/pdf/2404.18416)
