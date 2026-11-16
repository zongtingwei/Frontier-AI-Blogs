# AI System for Fetal Ultrasound in Low-Resource Settings

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d4420ae053b4710b274bfe177c5374f4bf13020b5051efc35d6b48312724bb99.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Google Health, working with Zambia and the University of North Carolina, developed an end-to-end AI system that estimates gestational age (GA) and screens for non-cephalic fetal presentation from 'blind sweep' ultrasound videos collected by novice operators trained for only 8 hours, without intermediate fetal biometry. Data came from the US FAMLI cohort and a Zambia novice-user study (Sept 2018–June 2021); the model (MobileNetV2 plus grouped-convolution LSTM) was trained only on sonographer blind-sweep data and runs offline on Android phones via TensorFlow Lite. The GA model met a non-inferiority margin of ≤1 day versus standard biometry: MAE difference -1.4 days (95% CI -1.8 to -0.9) for sonographers with standard devices, -0.6 days (95% CI -1.7 to 0.5) for novices, and -0.21 days on the low-cost Butterfly IQ; a simplified 2-sweep protocol (~20 seconds) remained non-inferior. The presentation model achieved AUC-ROC 0.977 (sensitivity 0.938, specificity 0.973) on a 613-case test set (65 non-cephalic, 10.6%), AUC-ROC 0.992 on the novice subset, outputs an inverse-variance scan-quality feedback score, and completes inference in 0.2–1.0 seconds on GPU phones like Pixel 3/4.

## Practical use

Useful for understanding end-to-end design of obstetric ultrasound AI for low-resource settings: novice-friendly blind-sweep protocols, a simplified 2-sweep flow, real-time quality feedback, low-cost device compatibility, and on-phone offline inference, plus reporting of non-inferiority statistics and mixed-effects regression analysis.

## Evidence and limitations

Small samples limit subgroup evaluation; very few cases under 12 or over 37 weeks, so extrapolation there is unverified; limited non-cephalic cases yield wide confidence intervals. The study was partly Google-funded with many Google authors; the authors themselves note that larger prospective clinical evaluation is needed, so results are research-stage and not clinical efficacy conclusions.

[Source](https://arxiv.org/pdf/2203.10139)
