---
article_id: c97935a9aa6c57cc27a5
source_content_hash: 3c13a375956cbf6e8f2ca28d4e96839ce11708e1bb66de91e536ee4b2df7e5be
source_summary_hash: e1366031631e71cc017494f4b70eaf34f3ca0cea895f0dac1b2bfba7b4279a92
generated_at: '2026-11-13T15:29:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the red-teamers were unable to reidentify any users or find any violation
  of our threat model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 96df3b0778506ed800af651d1fe8c01c5777a173251289221e02afb902be8074
---

# Appendix on Anthropic Insights Research Partnerships: Procedures, Privacy Audits, and the Threat Model

This appendix to “Enabling Independent Research on How People Use Claude” details an external research pilot launched in February 2026 by Anthropic's societal impacts team with laboratories at Stanford and Oxford and with METR: partners led the research questions and designs, while Anthropic retained review rights only for privacy, confidential information, and research accuracy; Claude answered researcher-defined facets, or questions, about sampled conversations, clustering open-ended answers by similarity and directly aggregating multiple-choice and numerical answers. After configurations were validated on public WildChat data, the Stanford and Oxford runs each used approximately 250,000 Claude.ai conversations and METR used approximately 250,000 Claude Code conversations from Free, Pro, and Max users during April–May 2026, excluding Team, Enterprise, and API data; review removed 1.9% of Stanford's clusters, representing 4.28% of conversations, 3.33% of Oxford's clusters, representing 3.85%, and 1.8% of METR's clusters, representing 2.96%, mainly for descriptions of bypassing safeguards, and the outputs were published on HuggingFace. External researchers never accessed raw conversations, and an Imperial College London privacy red team given two weeks and $1,000 in Claude credits reidentified no users but found distinctive wording associated with widely used tools in cluster descriptions, including links to an open-source project, prompting plans to increase minimum cluster user counts and improve description generation; the appendix also defines a threat model based on the EDPB's three anonymization criteria and the UK ICO's “motivated intruder,” covering identity linkage, attribute disclosure, and small-group and organizational disclosure, and warns that forced classification can exaggerate problems, descriptions emphasize the most concerning conversations, approximately 3% of conversations do not fit their assigned cluster, and approximately 10% span multiple topics, making clusters unsuitable for precise estimates of harm prevalence.

## Practical use

The appendix gives researchers using published Anthropic Insights data an official basis for understanding sampling and removal rates, interpreting outputs, and reusing its privacy threat model for similar releases. Its guidance helps avoid treating clusters as precise statistics, for example by adding a “no issue” facet option, using classifiers to estimate prevalence, and using clusters for qualitative interpretation.

## Evidence and limitations

Results cover only Free, Pro, and Max consumer samples from April–May 2026, excluding Team, Enterprise, and API data; cluster descriptions are Claude-generated interpretations rather than objective measurements, and the original paper's approximately 3% accuracy figure applies only to topic facets, not model-behavior or sentiment facets. Finding no threat-model violations does not establish absolute anonymity, the threat model excludes Anthropic's general handling of user data and infrastructure security, and planned changes such as increasing minimum cluster user counts had not yet been implemented.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)
