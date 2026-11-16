# A new genome sequencing tool powered with our technology

Source: https://blog.google/innovation-and-ai/products/a-new-genome-sequencing-tool-powered-with-our-technology

# A new genome sequencing tool powered with our technology

![animation of a DNA strand](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/genome_keynote.gif) 

Genome sequencing provides a more [complete description of cells and organisms](https://www.earthbiogenome.org/), allowing scientists to uncover serious [genetic conditions](https://www.nih.gov/about-nih/what-we-do/nih-turning-discovery-into-health/rare-diseases) such as the [elevated risk for breast cancer](https://www.mdpi.com/2072-6694/10/12/524) or [pulmonary arterial hypertension](https://www.biorxiv.org/content/10.1101/2020.05.29.124255v1). While researching genomics has the potential to save lives and preserve people’s quality of life, it's incredibly challenging work.

[Back in January](https://blog.google/technology/health/advancing-genomics-better-understand-and-treat-disease/), we announced a partnership with [PacBio](https://www.pacb.com/press_releases/pacbio-and-google-collaborate-to-use-machine-learning-to-optimize-long-read-sequencing-data-analysis/), a developer of genome sequencing instruments, to further advance genomic technologies. Today, PacBio is introducing the Revio sequencing system, an instrument that runs on our deep learning technology, DeepConsensus. With DeepConsensus built right into Revio, researchers can quickly and accurately identify genetic variants that cause diseases.

### How Google Health’s technology works

Genome sequencing requires observing individual DNA molecules amidst a complex and noisy background. To address the problem, Google Health worked to adapt Transformer, one of our most influential existing [deep learning methods](https://ai.googleblog.com/2017/08/transformer-novel-neural-network.html) that was developed in 2017 primarily to understand languages. We then applied it to PacBio’s data, which uses fluorescence light to encode DNA sequences. The result was [DeepConsensus](https://github.com/google/deepconsensus).

Last year, we demonstrated that DeepConsensus was capable of [reducing sequencing errors by 42%](https://www.nature.com/articles/s41587-022-01435-7), resulting in better genome assemblies and more accurate identification of genetic variants. Although this was a promising research demonstration, we knew that DeepConsensus could have the greatest impact if it was running directly on PacBio’s sequencing instrument. Over the last year, we’ve worked closely with PacBio to speed up DeepConsensus by over 500x from its initial release. We’ve also further improved its accuracy to reduce errors by 59%.

Combining our AI methods and genomics work with PacBio’s instruments and expertise, we were able to build better methods for the research community. Our partnership with PacBio doesn’t stop with Revio. There’s limitless potential to make an impact on the research community and improve healthcare and access for people around the world.
