# Med-Gemini: Technical Report on Multimodal Medical AI Models Fine-tuned from Gemini

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2f8d13b2cdcc68ecc3e01bd3bac480d00e470473f2e99257774d3f6f15176779.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-05-07

Google's Med-Gemini family, fine-tuned from Gemini 1.5, includes Med-Gemini-2D for 2D medical images (chest X-rays, CT slices, pathology, dermatology, fundus), Med-Gemini-3D for 3D CT volumes using video encoding, and Med-Gemini-Polygenic, which encodes 7,415 polygenic risk scores as images for disease risk prediction. Training used about 7 million samples and 3.7 million medical images and cases, mostly free-text paired data from public and private datasets such as MIMIC-CXR and UK Biobank. Evaluation covered 22 datasets and 5 task types (8 out-of-distribution): expert reviewers judged Med-Gemini-2D chest X-ray reports as equivalent to or better than original radiologist reports in 57%/43% (normal/abnormal) of MIMIC-CXR cases and 96%/65% on IND1, with RadGraph F1 of 24.4% exceeding the prior best; Med-Gemini-3D achieved the first LMM-based 3D CT report generation, but only 17% of reports were equivalent or better and 53% clinically acceptable; chest X-ray classification and VQA beat SoTA or baselines on 17 of 20 tasks; Med-Gemini-Polygenic outperformed a linear PRS ensemble baseline on most of 14 health outcomes and generalized zero-shot to genetically related diseases. The report explicitly states performance and safety are not yet sufficient for clinical use.

## Practical use

Offers reference points for fine-tuning multimodal medical models (separate visual encoders for 2D, 3D, and genomics), clinically oriented benchmark design with expert evaluation scales, and concrete numbers for report generation, VQA, classification, and genetic risk prediction.

## Evidence and limitations

Evaluation covers only internal models; some training data (IND1, CXR-US2, CT-US1) are private and code and weights are not open-sourced. CXR expert assessment involved few radiologists with low-agreement readers removed; polygenic AUCs are an upper bound because GWAS was done within UK Biobank; 3D CT reporting was tested on only 92 non-contrast head/neck CTs with single-sequence access; MIMIC-CXR labels were revised so numbers are not fully comparable to other work; results are retrospective and cannot directly establish clinical effectiveness.

[Source](https://arxiv.org/pdf/2405.03162)
