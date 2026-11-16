# Using AI to Predict Progression to Exudative Age-Related Macular Degeneration

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-05-18

The study used anonymized OCT scans from 2,795 patients across seven Moorfields sites in London; each patient had exAMD in one eye and high risk in the other. Two deep convolutional networks processed the raw scan and a segmentation into thirteen anatomical tissue categories to estimate the other eye's risk of conversion within six months; compared with six experienced experts, the system performed as well as or sometimes better and showed less variability in agreement.

## Practical use

It demonstrates joint modeling of raw images and anatomical segmentations, expert benchmarking, and visualization of risk alongside tissue changes, offering a reference for follow-up of high-risk patients and the design of preventative-treatment studies.

## Evidence and limitations

It was not yet a product for routine clinical practice and did not demonstrate improved patient outcomes; results came from a selected high-risk Moorfields population, other demographics require evaluation, and false positives and costs remain concerns. At 90% specificity, sensitivity was only 34%, and threshold selection changes this tradeoff.

[Source](https://deepmind.google/blog/using-ai-to-predict-retinal-disease-progression)
