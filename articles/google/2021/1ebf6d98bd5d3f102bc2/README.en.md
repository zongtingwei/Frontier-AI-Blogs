# Translated Wikipedia Biographies Data Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b3d86069ac53a0bd517dcd24da3d8f92de706f271e98164ffe6110647c110055.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-06-01

The Translated Wikipedia Biographies dataset evaluates gender accuracy in long-form machine translation beyond single sentences, covering context-dependent gender errors such as Spanish pro-drop, neutral-to-gendered possessive pronouns (Spanish to English), and gender agreement in English-to-Spanish/German translation. It contains 138 instances drawn from the first 8-15 sentences of English Wikipedia articles: 126 are individuals with annotated perceived gender (63 masculine, 63 feminine; 51 and 57 by country), and 12 are rock bands or sports teams treated as genderless. Source text was scraped from English Wikipedia, targets were translated by independent paid professionals into Spanish and German, and labels/metadata were added manually; sampling was stratified from roughly 2,000 entities, grouped by occupation, geographically diverse by country, and gender-balanced. It is openly released under CC-BY-SA 3.0 (version 1.0, last updated June 2021, data collected in late 2020 and translated in early 2021), and the data card notes that non-binary individuals were not included because sufficiently many accurately reflecting instances could not be found at the time.

## Practical use

The dataset enables evaluation of machine translation systems' gender accuracy over multi-sentence text, particularly coreference, possessive pronouns, and gender agreement errors. Its balanced, country- and occupation-stratified design suits fine-grained error analysis in fairness research and can serve as a reference workflow for building similar gender evaluation sets.

## Evidence and limitations

The sample is small (138 instances), covers only English-to-Spanish and English-to-German directions and specific phenomena, and excludes non-binary individuals; perceived-gender labels are inferred from gendered indicators in the text rather than self-identification. Source text was cleaned (e.g., quotes removed) and Wikipedia content may have changed since, the dataset has no planned refresh or maintenance, and only 12 genderless entities (bands and teams) are included.

[Source](https://storage.googleapis.com/gresearch/translate-gender-challenge-sets/Data%20Card.pdf)
