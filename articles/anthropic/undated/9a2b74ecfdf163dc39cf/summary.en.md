---
article_id: 9a2b74ecfdf163dc39cf
source_content_hash: 71e58cf2c839e4275e98a7e61f667709b235d327e7ead3546da800f4efd230ca
source_summary_hash: 46ade64e8458274ad1b4e4c65ca25238c613d7cbde80c8bbe6f0075195e7c4da
generated_at: '2026-11-13T15:30:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: solves 64% of problems on an internal agentic coding evaluation, compared
  to 38%
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: d8b0abc29751f42e7d77407fbaa1ec4200ab3d717295fb3fc2e9c0bbf4d53148
---

# Claude 3.5 Sonnet System Card Addendum

The report introduces Claude 3.5 Sonnet, which Anthropic says surpassed its then-strongest model, Claude 3 Opus, in reasoning, coding, and vision while being faster and less expensive; scores included 59.4% on GPQA Diamond with zero-shot chain-of-thought, 90.4% on MMLU with five-shot chain-of-thought, 92.0% on HumanEval, and 71.1% on MATH, plus vision scores of 68.3% on MMMU, 67.7% on MathVista, and 95.2% on DocVQA, with improvements over the earlier Claude 3 series across five vision benchmarks. In an internal agentic coding evaluation based on real open-source pull requests, the model explored repositories and submitted patches in an offline sandbox, passing all tests on 64% of problems versus Opus’s 38%; safety evaluations covered CBRN, cybersecurity, and autonomy using quantitative concern thresholds, the RSP’s 4× effective-compute threshold was not triggered, and the model was classified as ASL-2, with independent predeployment testing by UK AISI and preliminary autonomy exploration by METR. Human-preference win rates against Opus reached 82% in law and 73% in both finance and philosophy, XSTest false refusals fell to 1.7% from Opus’s 8.3%, and Needle In A Haystack testing found 99.7% average recall within a 200k-token context.

## Practical use

The report provides release-era benchmark comparisons with Claude 3 Opus, GPT-4o, and Gemini 1.5 Pro, the design of its internal agentic coding evaluation, refusal-test results, and Anthropic’s RSP safety assessment process and basis for ASL classification at the time.

## Evidence and limitations

All results are Anthropic-reported release-time evaluations, and internal agentic coding results and human-preference win rates are not directly comparable with external benchmarks. HHH training may cause capability assessments to underestimate performance, the report notes that even Helpful-only models may yield low estimates, and the ASL-2 classification reflects the listed tests rather than guaranteeing coverage of all risks.

[Source](https://www-cdn.anthropic.com/fed9cc193a14b84131812372d8d5857f8f304c52/Model_Card_Claude_3_Addendum.pdf)
