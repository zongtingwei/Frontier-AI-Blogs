# Technical Report: Using a GPT-5-Driven Autonomous Lab to Optimize the Cost and Titer of Cell-Free Protein Synthesis

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/af3339839d7c047232fff790c17e3d0e1ea638092a2c4b3e6ef9e27ec3dee1a0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This technical report describes an autonomous laboratory developed by Ginkgo Bioworks and OpenAI: GPT-5 designs experiments, analyzes and interprets data, and generates hypotheses; Pydantic schemas validate its designs, Catalyst converts them into workflows across instruments, and Ginkgo's RAC-based cloud laboratory executes them, with human intervention mainly limited to preparing and loading or unloading reagents and consumables. To minimize the specific cost of producing sfGFP through Escherichia coli cell-free protein synthesis (CFPS), the system completed six rounds over six months using 480 384-well plates and 29,527 unique reaction combinations—more than 36,000 reactions and nearly 150,000 data points—ultimately achieving $422/g in 2 mL tubes, 40% below the $698/g state of the art reported by Olsen et al. (2025), while increasing titer 27% from 2.39 to 3.04 g/L; titer in 384-well plates increased 188%. Reported findings included HEPES buffering against pH collapse, an optimal potassium phosphate concentration of 5–10 mM, better performance with NMPs than NTPs, and an association between spermidine and higher titer, with further validation needed; only two of the 480 plates had fundamental design flaws, which the report interprets as evidence of very few hallucinations.

## Practical use

The report provides a complete architecture and quantitative results for an LLM-driven closed loop involving real wet-lab experiments, with open-source Pydantic validation schemas and CFPS formulation findings on buffering, phosphate, NMPs, and spermidine that can inform cost-optimization experiments. Its six-round iterative design and comparison of heuristic, random, and rubric-based scoring offer practical guidance for AI laboratory workflows.

## Evidence and limitations

The results are limited to an E. coli lysate system, the sfGFP benchmark protein, and 20 µL reactions; titers depend strongly on oxygenation differences among 384-well plates, 96-well plates, and 2 mL tubes, cost comparisons use Olsen et al.'s reagent-price assumptions, and tests of 12 additional proteins found only six visible by SDS-PAGE and nine detectable by HiBiT, indicating a need for protein-specific optimization. The authors describe GPT-5's medium- and long-term observations, including those on HEPES and spermidine, as plausible but requiring experimental validation; the association between heuristic scores and superior designs was not established, Catalyst protocols were written by humans and constrained GPT-5 to predefined operations, and all authors were employees of the two companies, making these company-reported results.

[Source](https://cdn.openai.com/pdf/5a12a3bc-96b7-4e07-9386-db6ee5bb2ed9/using-a-gpt-5-driven-autonomous-lab-to-optimize-the-cost-and-titer-of-cell-free-protein-synthesis.pdf)
