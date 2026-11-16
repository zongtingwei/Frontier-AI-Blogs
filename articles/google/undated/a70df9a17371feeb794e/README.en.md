# Android Security 2016 Year In Review

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2ce9433d8501684b314130f0cde3a1dd41ed47a4a40b1b08ac1756ff4782169d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Google's third annual Android security report covers security services, platform security, ecosystem data, and notable vulnerabilities. In 2016, Google's security services performed over 790 million device security scans daily; in Q4 only 0.71% of devices had a Potentially Harmful Application (PHA) installed, falling to 0.05% for devices that downloaded apps only from Google Play. Verify Apps uploaded roughly 1.8 million rare apps in 2016 (up 87% from 2015) and from September 2016 automatically blocked reinstallation attempts by PHAs (blocking 0.4%–1.2% daily); SafetyNet Attest API handled nearly 200 million requests daily (up ~25% from 2015) and added a basicIntegrity field. Platform changes in Android 7.0 included file-based encryption with Direct Boot, a re-architected mediaserver for component isolation, and stronger kernel memory protections with seccomp support. PHA install rates declined versus 2015 (out-of-Play install rate down ~47.2%), Ghost Push installation attempts fell over 90%; the report details PHA families such as Turkish Clicker, HummingBad, DressCode, Godless, and Gooligan plus vulnerabilities like Dirty Cow and Quadrooter. Monthly security bulletins fixed 655 vulnerabilities (133 critical) during the year, and 735 million devices reported a 2016 security patch level as of December 2016.

## Practical use

Provides official quantitative data and trend baselines for the 2016 Android ecosystem, including changes to PHA category definitions (WAP fraud renamed toll fraud, plus a new Mobile Unwanted Software category), PHA family behaviors, the monthly security patch system, and bug bounty operations. It is a useful historical reference for studying mobile malware evolution, app store review mechanisms, and device security management policies.

## Evidence and limitations

Data come from Google's own SafetyNet and Verify Apps systems, so they are vendor-reported and cannot be independently verified; a Q3 2016 change in how Verify Apps counted devices affects cross-period comparisons. HummingBad and Gooligan spread mainly outside Google Play and no detailed country-level distribution is given; some families (DressCode) showed no observed malicious activity and were precautionary warnings only. The report reflects conditions in and before 2016 and does not represent current Android security mechanisms.

[Source](https://source.android.com/static/docs/security/overview/reports/Google_Android_Security_2016_Report_Final.pdf)
