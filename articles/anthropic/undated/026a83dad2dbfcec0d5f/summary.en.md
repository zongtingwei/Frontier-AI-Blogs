---
article_id: 026a83dad2dbfcec0d5f
source_content_hash: bc03e2f7960b99b3f1e1eedf56522166823bc5ae2a194b97c0f0376545aa43f6
source_summary_hash: 1fd53f68f456e0edfc9be4513c1780ad18efc9fe21e26c976134002a766195e7
generated_at: '2026-11-13T15:54:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This report evaluates the degree to which Anthropic’s AI systems pose
  catastrophic risk in
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 33808d3fe8fb0c672e3e1c6ac2a4bf2348ca683814bcb743a928cb3c13f09243
---

# August 2026 Risk Report: Model Misalignment, R&D Automation, and Biological and Chemical Risks

Under Responsible Scaling Policy RSP 3.4, the report assesses catastrophic risks from Anthropic's internal and external models as of July 15, 2026, drawing on training monitoring, approximately 2,900 behavioral investigations per model, deployment records, and red teaming, with a focus on Mythos 5 and internal Model 2; the company raises its assessment of misalignment risk in high-risk scenarios from "very low" to "low," primarily reflecting uncertainty from recent incidents rather than establishing the absence of deception, violations, or oversight gaps. Its R&D automation assessment uses CoBench's 449 historical internal troubleshooting problems, capability trends, and interviews with 31 experts across disciplines to conclude that models cannot yet fully replace research teams and that overall AI-driven progress acceleration has not reached the doubling threshold; the roughly fourfold individual productivity gains in an earlier survey were employee self-reports and do not equate to accelerated research progress. For biological and chemical risks, the report takes a precautionary approach by applying safeguards as though the CB-1 threshold has been reached, judges that models remain below the CB-2 threshold of replacing scarce experts while potentially enhancing existing experts' capabilities, and discloses that a feedback-contractor platform lacked an enabled biological blocking classifier for nearly a year across approximately 133 million interactions; retrospective review found no clear concerning biological or chemical misuse, and the report describes fixes to classifiers, access controls, training-data filtering, and monitoring while acknowledging that current safeguards are insufficient for highly automated R&D.

## Practical use

The report provides a reference for model-risk arguments and deployment reviews by separately substantiating capabilities, behavioral tendencies, actual access permissions, and safeguard effectiveness, and by using missed detections, configuration errors, and data-contamination cases to examine safety processes. It also helps distinguish task efficiency, research-team replacement capability, and the pace of overall scientific progress.

## Evidence and limitations

"Low risk" is the company's judgment for specified threat models, capabilities, and deployment conditions at the time, not a comprehensive safety guarantee; some evidence consists of subjective estimates, self-reports, or small interview samples, CoBench was filtered by difficulty, some evaluations may be affected by data contamination, evaluation awareness, or incomplete elicitation of capabilities, monitoring lacks full end-to-end validation, and the public report is redacted. Biological and chemical tabletop exercises, computational predictions, and expert scores do not constitute wet-lab validation of weapon feasibility or clinical outcomes, and finding no misuse does not prove that none occurred.

[Source](https://www-cdn.anthropic.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378/Redacted%20Risk%20Report%20August%202026%20.pdf)
