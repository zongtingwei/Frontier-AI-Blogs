# Open Images Extended - MIAP Data Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e06afa7a3dd652e293046a664c8c79a30e23b49fe7c989a13adf8ae3c48d5ad0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces the Open Images Extended - MIAP dataset for fairness research and evaluation in person detection. It randomly samples 100,000 images from Open Images V6 containing at least one person box (70,000 train, 7,410 validation, 22,590 test), with 454,331 human-annotated person bounding boxes. Each box adds perceived gender presentation (predominantly feminine, predominantly masculine, unknown) and perceived age range (young, middle, older, unknown) on top of Open Images V6 attributes, annotated by paid workers in India, with young boxes always marked unknown for gender. The label distribution is skewed toward predominantly masculine (38.3%) and unknown (39.5%) gender, and middle (51.4%) versus only 2.0% older age; unknown-labeled boxes tend to be smaller (48.5% of boxes unknown on both attributes are under 1% of image area), and nearly 100,000 boxes lack corresponding annotations in Open Images V6. The report states labels reflect third-party visual perception rather than actual identity and explicitly prohibits building gender or age classifiers with the dataset.

## Practical use

Useful for training and evaluating person/object detection models and running fairness evaluations grouped by perceived gender presentation and age range; combined with Open Images V6 it can fill in missing person-box annotations. The report also gives guidance for joint use (negative samples should only come from images with image-level negative labels).

## Evidence and limitations

Labels are annotators' appearance-based perceptions, not true age or gender identity, and may not match individuals' self-identification; the distribution is skewed toward masculine, unknown, and middle. The dataset contains no images without people, limiting negative-sample sources in joint training.

[Source](https://storage.googleapis.com/openimages/open_images_extended_miap/Open%20Images%20Extended%20-%20MIAP%20-%20Data%20Card.pdf)
