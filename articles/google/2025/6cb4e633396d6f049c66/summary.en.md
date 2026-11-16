---
article_id: 6cb4e633396d6f049c66
source_content_hash: 0129190b675685430aec7c971b55defaf1c476b21052e46365de0fa7cc2c837d
source_summary_hash: 734ac61f71fd6b2d97d4a04c4238962e17392c0840b21ad3a498833b4566109e
generated_at: '2026-11-16T15:49:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reducing expert review and model update times from weeks to under an
  hour
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:50+00:00'
  input_hash: baa15fbc3aa9e24bf710f652bada4a77e0a46d404670798afef2273e7bcd0157
---

# The Search for Squawk: Agile Modeling in Bioacoustics

The report presents an agile modeling workflow for passive acoustic monitoring (PAM): precompute embeddings for all audio using a fixed birdsound foundation model (Perch, or the coral-reef-oriented SurfPerch, taking 5-second 32 kHz audio and outputting 1280-dimensional embeddings), use vector search to rapidly generate training samples, then train linear classifiers with iterative labeling via a top 10 + quantile active learning strategy, cutting expert review and model update times from weeks to under an hour. Three real-world cases: at Hawaii's Hakalau refuge, classifying adult/juvenile 'Akikōlea ('Akiapōla'au) and 'Alawī (vector search was roughly 43x faster than manual linear scanning, averaging 2.5 seconds of review per sample, with juvenile monitoring used to assess breeding success); an Indonesia Mars coral reef restoration project used SurfPerch to model 9 fish sound types with 3.09 hours of manual labeling in total, achieving classifier ROC-AUC of at least 0.98, with healthy sites averaging more daily detections (483±342) than restored (369±143) and degraded sites (72±67); and Christmas Island modeling three near-endemic bird species with almost no training data, where embedding 268,000 hours of audio took less than a day on an HPC and ROC-AUC exceeded 0.95 in all cases. Simulation experiments (Hawai'i, Anuraset, Weldy datasets, 1200 simulations) showed birdsound-trained embeddings outperform general audio embeddings (AudioMAE, VGGish, YAMNet), the top 10 + quantile active learning strategy is robust across data abundance, the choice of search scoring function matters little, and balanced search queries help retrieve rare vocalization types.

## Practical use

Provides ecology and conservation researchers with reusable workflow design and practical guidance: embedding model choice (birdsound-trained models like BirdNet v2.3, Perch, SurfPerch outperform general audio models), active learning strategy (top 10 + quantile), handling multiple vocalization types (balanced queries), and sampling practices at large scale; the time costs and classifier quality figures in the case studies can be used to estimate labeling and compute costs for one's own projects.

## Evidence and limitations

Classifier quality in the three case studies was estimated from field validation data, and evaluation results depend on per-site data and embedding model quality; most coral reef sound types (sonotypes) were not verified to specific species in the field, and the biological source of the 'croak' is unknown; the Hawaii case design cannot distinguish elevation from ecotype effects, and juvenile call density may be affected by recorder-to-nest distance. The active learning conclusions come from simulations on already-labeled datasets rather than end-to-end validation with real human annotators, and the report describes the methods and results as of the June 2025 version, with extensions such as ANN search not yet empirically tested.

[Source](https://arxiv.org/pdf/2505.03071)
