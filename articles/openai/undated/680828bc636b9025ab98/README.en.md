# ChatGPT and Wage Information Searches: The WorkerBench Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/fd95ee486aeddb30340f504e4863ac67e804cb924b2bed8f7f6f6dd162754775.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report analyzes wage, compensation, and income messages in US consumer ChatGPT, averaging nearly 3 million daily in January–February 2026, with compensation calculations accounting for 26.3%, specific jobs for 18.5%, and entrepreneurial income for 18.4%; occupational wage searches concentrated in creative and sports work, management, healthcare, and transportation, where pay is less transparent or training investments are larger, with creative arts, management, and healthcare technical occupations most overrepresented relative to employment shares, while entrepreneurial queries focused on the creator economy, professional services and consulting, and personal services. Gender differences were relatively small across the overall message distribution, at approximately ±1.2–3.2 percentage points, but larger for entrepreneurial queries, including +9.2 percentage points for personal services and −6.8 for skilled trades; search shares correlated positively with within-occupation wage dispersion (r=0.69) and median wages (r=0.44). The report also introduces WorkerBench, which evaluates GPT-5.4 against 2024 BLS OEWS national occupational mean annual wages: mean absolute error was $101, mean absolute percentage error was 0.1%, 99.8% of numerical estimates fell within 10% of the benchmark, and average bias was $37.

## Practical use

The observed distribution of wage searches and gender differences can inform research on information frictions in labor economics, while WorkerBench’s methods and metrics provide a framework for assessing occupational wage-answer accuracy. For users, the results suggest that national occupation-level wage queries can produce answers close to official benchmarks.

## Evidence and limitations

Usage data were deidentified and aggregated, researchers did not directly inspect user messages, and gender was inferred from name datasets rather than self-reported. Accuracy findings apply only to 2024 national OEWS occupational mean annual wages, excluding local labor markets, company-specific pay, bonuses, overtime, equity, benefits, and experience differences; correlations between searches and wage dispersion are descriptive rather than causal.

[Source](https://cdn.openai.com/pdf/ChatGPT-and-the-price-of-work_report.pdf)
