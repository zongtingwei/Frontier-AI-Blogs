# Clinically applicable deep learning for diagnosis and referral in retinal disease

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/6a621ac2cbc41e0499ed2c18d657709a8c3b67388ce7b3a8a56c9512960378ae.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This author-version report (De Fauw et al., Nature Medicine 2018) describes a two-stage framework developed by DeepMind with Moorfields Eye Hospital: a 3D U-Net segmentation network converts OCT scans into tissue segmentation maps covering 15 classes of anatomy, pathology, and artifacts, and a classification network then outputs four referral recommendations (urgent, semi-urgent, routine, observation only) plus probabilities for over ten accompanying lesions. The segmentation network was trained on only 877 sparsely annotated Topcon OCT scans (roughly 3–5 labeled slices per scan), and the classification network on 14,884 scans from 7,621 patients. On a retrospective test set of 997 patients, the framework's referral error rate was 5.5%, comparable to the two best retina specialists (6.7%, 6.8%) and significantly better than the OCT-only performance of the other six experts, with no severe errors classifying urgent patients as observation-only; when weighted by expert-defined clinical costs, the framework scored lower than all specialists. For cross-device generalization, directly applied to Heidelberg Spectralis scans the error rate was 46.6%, but adding only 152 segmentation-labeled scans from the new device (leaving the classifier unchanged) reduced the error rate to 3.4% on a 116-case test set, validating segmentation as a device-agnostic intermediate representation. AUCs for most lesions exceeded 99% and all exceeded 96%. The framework uses a 5×5 ensemble of segmentation and classification models to estimate uncertainty and includes an interactive segmentation visualization viewer.

## Practical use

Serves as a reference case for medical imaging AI system design: how a decoupled two-stage architecture reduces annotation cost and enables cross-device transfer (only ~150 segmentation labels per new device), how ensembles quantify uncertainty, how interpretable intermediate segmentation maps integrate into clinical workflows, and how to benchmark against specialists using retrospective gold standards and two-sided exact binomial tests.

## Evidence and limitations

It is a retrospective study whose gold standard relied on post-hoc chart review rather than prospective validation; data came from one hospital (Moorfields) and two OCT device types (37 devices), with referral mappings based on the UK NHS, leaving applicability to other regions and pathways unverified. Lesion evaluation used majority voting among eight experts as a silver standard, introducing bias in assessing the framework; the classifier took only OCT segmentation maps (no fundus photos or clinical information, which improved some experts' performance), the authors noted randomized controlled trials were still needed, and the code was not open-sourced due to proprietary components.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/a-major-milestone-for-the-treatment-of-eye-disease/De%20Fauw%20et.%20al%20Nature%20Medicine%202018.pdf)
