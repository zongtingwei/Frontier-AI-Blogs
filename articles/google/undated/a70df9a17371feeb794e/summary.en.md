---
article_id: a70df9a17371feeb794e
source_content_hash: 2a6927afdc1caad651d4d7e6a771a2be1b007f0ae5f7b687fb15665129f2fc8a
source_summary_hash: eb3cad655b714e3c4381ee17801f07d787b0ec9bbee4ed36881d4eeebe5befb9
generated_at: '2026-11-16T15:51:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In 2016, Google’s security services conducted over 790 million device
  security scans daily
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: ee8d62eb62aaffa2391ed1c5445eac675e33e68da4b65e995a6a95e7306c7744
---

# Android Security 2016 Year In Review

Google's third annual Android security report covers security services, platform security, ecosystem data, and notable vulnerabilities. In 2016, Google's security services performed over 790 million device security scans daily; in Q4 only 0.71% of devices had a Potentially Harmful Application (PHA) installed, falling to 0.05% for devices that downloaded apps only from Google Play. Verify Apps uploaded roughly 1.8 million rare apps in 2016 (up 87% from 2015) and from September 2016 automatically blocked reinstallation attempts by PHAs (blocking 0.4%–1.2% daily); SafetyNet Attest API handled nearly 200 million requests daily (up ~25% from 2015) and added a basicIntegrity field. Platform changes in Android 7.0 included file-based encryption with Direct Boot, a re-architected mediaserver for component isolation, and stronger kernel memory protections with seccomp support. PHA install rates declined versus 2015 (out-of-Play install rate down ~47.2%), Ghost Push installation attempts fell over 90%; the report details PHA families such as Turkish Clicker, HummingBad, DressCode, Godless, and Gooligan plus vulnerabilities like Dirty Cow and Quadrooter. Monthly security bulletins fixed 655 vulnerabilities (133 critical) during the year, and 735 million devices reported a 2016 security patch level as of December 2016.

## Practical use

Provides official quantitative data and trend baselines for the 2016 Android ecosystem, including changes to PHA category definitions (WAP fraud renamed toll fraud, plus a new Mobile Unwanted Software category), PHA family behaviors, the monthly security patch system, and bug bounty operations. It is a useful historical reference for studying mobile malware evolution, app store review mechanisms, and device security management policies.

## Evidence and limitations

Data come from Google's own SafetyNet and Verify Apps systems, so they are vendor-reported and cannot be independently verified; a Q3 2016 change in how Verify Apps counted devices affects cross-period comparisons. HummingBad and Gooligan spread mainly outside Google Play and no detailed country-level distribution is given; some families (DressCode) showed no observed malicious activity and were precautionary warnings only. The report reflects conditions in and before 2016 and does not represent current Android security mechanisms.

[Source](https://source.android.com/static/docs/security/overview/reports/Google_Android_Security_2016_Report_Final.pdf)
