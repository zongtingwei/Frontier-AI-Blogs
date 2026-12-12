# AlphaFold Kinome (AFK) technical report: structure-based prediction of Ser/Thr kinase signalling across evolution

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/4799be8620259c2a59425d8ba997f53004e7070b18a9055c9d029caf6efe8bab.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

AFK adds LoRA adapters and 16 prediction heads to a frozen AlphaFold 3 backbone, predicting kinase–substrate interactions (KSI) from full-length kinase and substrate sequences plus Mg2+ and ADP cofactors, outputting rankings and calibrated probabilities. Training used ~15,000 literature-curated human and mouse Ser/Thr pairs from GPS 6.0, supplemented by ~4,400 high-confidence pairs mined from cell-extract mass spectrometry via self-training, with AI agents removing suspect negative examples. On 617 held-out human sites across 372 kinases, AFK achieved a median top-known-kinase rank (MTKR) of 12, beating PSSM (33) and sequence models KolossuS (44) and DARKIN (46); under ETD@10 trust stratification, MTKR ranged from 51 (lowest tier) to 5 (highest). In zero-shot cross-species testing, AFK scored MTKR 4/109 on 284 validation sites in fission yeast and recovered 79% (33/42) of annotated kinase–substrate links across six pathways (~17% random). In vivo validation using the analog-sensitive ark1.as3 allele plus quantitative phosphoproteomics showed Ark1 inhibition caused rapid dephosphorylation of 16 sites on 14 proteins (11 newly discovered), with AFK ranking 8 of those sites first and 13 in the top five. AFK also released 154.7 million kinase–site predictions (548,045 sites, 1,303 kinases) across humans and five model organisms on AFDB.

## Practical use

Users can query ranked upstream kinase candidates with confidence tiers (ETD@10, calibrated probabilities) for phosphorylation sites in human, mouse, fly, worm, budding yeast and fission yeast, generating hypotheses and narrowing candidate kinases for screening experiments. Correlation between ETD and MS localization probabilities suggests use as orthogonal quality control in MS discovery, and kinome clustering can generate functional hypotheses for uncharacterized proteins (retrospective examples include CHERP splicing and VSIG10L cell adhesion).

## Evidence and limitations

AFK covers only serine/threonine kinases; tyrosine kinase predictions were neither evaluated nor released. It does not model non-catalytic regulatory subunits (e.g., cyclin-mediated trans-docking), performs worse on low-homology kinases with divergent sequences, predicts biochemical compatibility rather than guaranteed in vivo events (requiring cellular context and experimental validation), some apparent false positives may be unannotated true substrates, and Ark1 validation was limited to fission yeast mitotic context. Full methods, code and model weights await formal peer-reviewed publication.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf)
