# Reconstructing molecular structures with AI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

OpenAI and Ligo Biosciences built CryoAnalysisBench, a 100-task benchmark covering cryo-EM work: 50 density-map reconstructions, 30 atomic model builds, 10 end-to-end pipelines from raw movies to models, and 10 local resolution improvements, spanning complexes from 40 kDa to 3.4 MDa including adenovirus particles. In isolated containers without RELION, Coot, or internet access, GPT-6.2 Astra autonomously wrote GPU-accelerated code for motion correction, particle picking/classification, and refinement; on three standard samples its half-map resolutions matched deposited values within 0.1 Å (apoferritin 1.50 Å, beta-galactosidase 1.76 Å, 20S proteasome 2.03 Å), with some datasets analyzed in hours. For model building, over 80% of complexes had backbone C-alpha lDDT above 0.85, and some models showed better geometry than the deposited structures.

## Practical use

Readers get the benchmark's task design, scoring, and Astra's concrete resolution and model-quality figures with and without specialized software, helping gauge where AI agents currently stand and fall short in cryo-EM workflows, such as how early decision errors propagate through later analysis.

## Evidence and limitations

Results come from a vendor-built benchmark, not independent validation or real structural biology output; the report acknowledges Astra reached expert-level performance mainly on simpler complexes, while early missteps hurt performance on harder cases. The finding only indicates frontier AI agents are approaching practical utility.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
