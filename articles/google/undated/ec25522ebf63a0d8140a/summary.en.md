---
article_id: ec25522ebf63a0d8140a
source_content_hash: f878a9df9db9eae5f89d5637146e0e6454352b179db3b31c98d7edb8afa8bade
source_summary_hash: e2c1d3be88c716d73016de9401dcf7de8d4206ced014884de7ce291a7e680e37
generated_at: '2026-11-16T15:51:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This dataset was created for fairness research and
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: 74a80c11f685edbc45a517eae63a274e61a51a92690097e5429c52cda8560caf
---

# Open Images Extended - MIAP Data Card

The report introduces the Open Images Extended - MIAP dataset for fairness research and evaluation in person detection. It randomly samples 100,000 images from Open Images V6 containing at least one person box (70,000 train, 7,410 validation, 22,590 test), with 454,331 human-annotated person bounding boxes. Each box adds perceived gender presentation (predominantly feminine, predominantly masculine, unknown) and perceived age range (young, middle, older, unknown) on top of Open Images V6 attributes, annotated by paid workers in India, with young boxes always marked unknown for gender. The label distribution is skewed toward predominantly masculine (38.3%) and unknown (39.5%) gender, and middle (51.4%) versus only 2.0% older age; unknown-labeled boxes tend to be smaller (48.5% of boxes unknown on both attributes are under 1% of image area), and nearly 100,000 boxes lack corresponding annotations in Open Images V6. The report states labels reflect third-party visual perception rather than actual identity and explicitly prohibits building gender or age classifiers with the dataset.

## Practical use

Useful for training and evaluating person/object detection models and running fairness evaluations grouped by perceived gender presentation and age range; combined with Open Images V6 it can fill in missing person-box annotations. The report also gives guidance for joint use (negative samples should only come from images with image-level negative labels).

## Evidence and limitations

Labels are annotators' appearance-based perceptions, not true age or gender identity, and may not match individuals' self-identification; the distribution is skewed toward masculine, unknown, and middle. The dataset contains no images without people, limiting negative-sample sources in joint training.

[Source](https://storage.googleapis.com/openimages/open_images_extended_miap/Open%20Images%20Extended%20-%20MIAP%20-%20Data%20Card.pdf)
