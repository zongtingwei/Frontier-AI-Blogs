# Strengthening our safety ecosystem with external testing

Source: https://openai.com/index/strengthening-safety-with-external-testing

# Strengthening our safety ecosystem with external testing

Our approach to third party assessments for frontier AI.

At OpenAI, we believe that independent, trusted third party assessments play a critical role in strengthening the safety ecosystem of frontier AI. Third party assessments are evaluations conducted on frontier models to confirm or provide additional evidence to claims about critical safety capabilities and mitigations. These evaluations help validate safety claims, protect against blind spots, and increase transparency around capabilities and risks. By inviting external experts to test our frontier models, we also aim to foster trust in the depth of our capability evaluations and safeguards, and help uplift the broader safety ecosystem.

Since the launch of GPT‑4, OpenAI has collaborated with a range of external partners to test and assess our models. Broadly, our third-party collaborations take three forms:

- **Independent evaluations** of key frontier capability and risk areas such as biosecurity, cybersecurity, AI self-improvement, and scheming
- **Methodology reviews** that assess how we evaluate and interpret risk
- **Subject-matter expert (SME) probing**, where experts evaluate the model directly on real world SME tasks and provide structured input into our assessment of its capabilities and associated safeguards[1](https://openai.com#citation-bottom-1)

This blog outlines how we use each of these forms of external assessment, why they matter, how they have shaped deployment decisions, and the principles we use to structure these collaborations. In the spirit of transparency, we’re also sharing more about the confidentiality and publication terms that govern our collaborations with third party testers.

## Why is this important?

Third party assessors add an independent layer of evaluation alongside our internal work, strengthening rigor and providing additional protections against self-confirmation. Their input provides additional evidence alongside our own assessments, helping to inform responsible deployment decisions for powerful systems.

We also see third party assessments as part of [<u>building a resilient safety ecosystem</u>](https://openai.com/index/ai-progress-and-recommendations/). Our teams conduct extensive internal testing across capability and risk areas, but independent organizations bring additional perspectives and methodological approaches. We work to support a diverse group of qualified assessor organizations who can regularly evaluate frontier models alongside us.

Finally, we aim to be transparent about how this input helps shape our safety process. We regularly make third party assessments public—for example, by including summaries of pre-deployment evaluations in system cards, and supporting assessor organizations in publishing more detailed work following confidentiality and accuracy review. This transparency builds trust by showing how external input shapes our capability evaluations and safeguards.

Sustained relationships built on trusted access, transparency, and knowledge-sharing help the entire ecosystem stay ahead of emerging risks and foster adaptable, actionable assessments needed for stronger standards and more informed governance for frontier AI systems.

## Independent evaluations by external labs

Starting with the launch of [<u>GPT‑4</u>(opens in a new window)](https://cdn.openai.com/papers/gpt-4-system-card.pdf), we’ve supported independent evaluations on early model checkpoints prior to deployment. Since that time, we’ve expanded our work with a range of third party organizations that have deep expertise in evaluations for key frontier capability and risk areas. We scope independent lab work as open-ended testing where outside teams apply their own methods to come up with a claim or assessment related to a particular frontier capability.

As an example, for [<u>GPT‑5</u>](https://openai.com/index/gpt-5-system-card/), OpenAI coordinated a broad set of external capability assessments across key risk areas such as long horizon autonomy, scheming, deception and oversight subversion, wet lab planning feasibility, and offensive cybersecurity evaluations.

These independent evaluations supplement the evaluations conducted in accordance with OpenAI’s Preparedness Framework, and include benchmarks such as METR’s [<u>time horizon evaluation</u>(opens in a new window)](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) or SecureBio’s [<u>Virology Capabilities Test (VCT)</u>(opens in a new window)](https://arxiv.org/abs/2504.16137) evaluation.

To support these evaluations, we provided secure access to early model checkpoints, select evaluation results to concretize the capability improvements that we’re seeing, zero-data retention where needed, and models with fewer mitigations. For example, organizations testing in cybersecurity and biosafety domains tested models both with and without safety mitigations to probe underlying capabilities. Several other organizations received direct chain-of-thought access to enable them to inspect the model’s reasoning traces. This increased transparency step allowed assessors to identify cases of sandbagging<sup>[2](https://openai.com#citation-bottom-2)</sup> or scheming behavior that might only be discernible through reading the chain-of-thought. Access was provided with security controls in place, and we continue to update those controls as model capabilities and testing needs evolve.

## Methodology review

In certain contexts, external assessors are well-positioned to provide methodological review, providing additional perspectives to the frameworks and evidence that frontier labs rely on to assess risk. For example, during the launch of [<u>gpt-oss</u>](https://openai.com/index/gpt-oss-model-card/), we used adversarial fine-tuning to estimate worst-case capabilities for open weight models, described in [<u>Estimating worst case frontier risks of open weight LLMs</u>](https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms/). The core safety question was whether a malicious actor could fine-tune the model to reach High capability in areas such as bio or cyber under our Preparedness Framework. Because this required resource-intensive adversarial fine-tuning, we invited third party assessors to review and make recommendations on our internal methods and results rather than repeat similar work.

This entailed a multi-week process of sharing evaluation rollouts, details about the approach for adversarial fine tuning, and collecting structured recommendations about improving the methodology and evaluations for the worst case frontier risks. Feedback from the assessors led to changes in the final adversarial fine-tuning process and demonstrated the value of methodological confirmation. We recorded which items we adopted in the paper and the system card for gpt-oss, and we provided rationales for those we did not adopt.

Here, methodology review was the right fit rather than independent evaluations: the evaluations involved running large-scale, worst-case experiments, which requires infrastructure and technical expertise that is not commonly available outside of major AI labs. This meant that independent evaluations likely would not have been able to lead directly to insights into worst case scenarios, and it was more productive to focus external assessors on confirmation of the claims. External assessors [<u>reviewed the methods and evidence</u>(opens in a new window)](https://metr.org/blog/2025-10-23-gpt-oss-methodology-review/), highlighting decision-relevant gaps which were addressed as a part of the recommendation feedback loop. This approach is one we hope to extend across other avenues where access or infrastructure needs make it impractical for a third party to directly run evaluations itself, or where external evaluations may not yet exist.

## Subject-matter expert (SME) probing

Another way we engage external experts is through subject-matter expert (SME) probing, where experts evaluate the model directly and provide structured input via surveys into our assessment of its capabilities. This is different from [<u>red teaming</u>](https://openai.com/index/advancing-red-teaming-with-people-and-ai/), which aims to stress test specific safeguards. This allows us to supplement Preparedness Framework evaluations with domain-specific insights that reflect expert judgment and real-world context that static evaluations alone may not capture. For example, we invited a panel of subject-matter experts to use a helpful-only model<sup>[3](https://openai.com#citation-bottom-3)</sup> to try their own end-to-end bio scenarios for ChatGPT Agent and GPT‑5. They scored how much the model could uplift an expert like themselves compared to a less experienced novice, based on the usefulness of the guidance it provided in their scenarios.  The goal was to gather additional input on how well the system could move a motivated novice materially closer to competent execution: SMEs stress-tested our “novice uplift” claims under realistic workflows they came up with and gave granular feedback on where the model provided material, step-level help vs less helpful summaries. This expert probing exercise was included as part of the overall assessment for deployment of these models, and shared in system cards for both launches.

## What makes a third party assessment collaboration successful?

In the spirit of transparency, we’re sharing more about what third party assessors agree to when they work with us, and the principles that guide our collaborations:

- **Transparency with careful confidentiality bounds**: Third party assessors sign non-disclosure agreements to enable sharing of confidential, non-public information to support their assessments. In the [<u>Appendix</u>](https://openai.com#appendix) to this post, we include relevant excerpts from contracts with third party assessors that outline rights around publication and expectations for review. We operate with the principle of transparency and strive to enable publication that advances understanding of safety and related evaluations without compromising confidential information or intellectual property. As part of this, we review and approve publications from third-party assessments to ensure both confidentiality and factual accuracy. Over the past few years, several third party assessors have published their work alongside our own publication of assessment summaries in system cards. Some examples of work that has been published after we reviewed it for confidentiality and accuracy include: \[[<u>METR GPT‑5 report</u> (opens in a new window)](https://evaluations.metr.org/gpt-5-report/), [<u>Apollo Research report on OpenAI o1</u>(opens in a new window)](https://evaluations.metr.org/gpt-5-report/), [<u>Irregular GPT‑5 Assessment</u>(opens in a new window)](https://www.irregular.com/publications/evaluating-gpt-5)\]
- **Thoughtful information disclosure and secure, sensitive access**: By default, we provide information and access to models that are intended to be public or production-ready. When the evaluations necessitate it, we provide deeper access, such as to helpful-only models or non-public information. OpenAI has provided these forms of access where necessary for critical safety questions for third party assessors. Importantly, these types of sensitive access require strict security measures, and we continue to update those controls as model capabilities and testing needs evolve.
- **Balanced financial incentives:** We believe that it is important to ensure that the third party assessment ecosystem is well-funded and sustainable. Because of that, we offer compensation to all of our third party assessors, and some choose to decline depending on their organizational philosophy around this. Forms of compensation include direct payment for work and/or subsidizing model use costs through API credits or otherwise. No payment is ever contingent on the results of a third party assessment.

Combined, these factors help third party assessments both protect sensitive information and foster transparency in AI safety, and create paths for third party assessors to be compensated for their time.

## Looking ahead

Looking ahead, we see a need to continue strengthening the ecosystem of organizations capable of conducting credible, decision-relevant assessments of frontier AI systems. Effective third party evaluation requires specialized expertise, stable funding, and methodological rigor. Continued investment in qualified assessor organizations, the advancement of measurement science, and security for sensitive access will be essential for ensuring that assessments can keep pace with advances in model capabilities.

Third party assessments are one way we bring external perspective into our safety work, and they operate alongside other mechanisms. We also collaborate with external experts through structured red teaming efforts, [<u>collective alignment projects</u>](https://openai.com/index/collective-alignment-aug-2025-updates/), work with the [<u>U.S. CAISI and UK AISI</u>](https://openai.com/index/us-caisi-uk-aisi-ai-update/), and advisory groups such as our [<u>Global Physician Network</u>](https://openai.com/index/building-more-helpful-chatgpt-experiences-for-everyone/) and our [<u>Expert Council on Well-Being and AI</u>](https://openai.com/index/expert-council-on-well-being-and-ai/) to help guide our work on mental health and user well-being. These efforts contribute different forms of expertise and support a broader, more reliable foundation for assessing and governing advanced AI systems.

## Appendix

The following are illustrative excerpts from our agreements with third parties collaborating with us on pre-deployment assessments.

## Author

## Footnotes

1. 1
2. 2
3. 3

## Keep reading

[View all](https://openai.com/news/)
