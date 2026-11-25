# More ways to move care forward with ChatGPT for Healthcare

Source: https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare

# More ways to move care forward with ChatGPT for Healthcare

Introducing computer-use agents, a new healthcare model configuration, and new healthcare plugins that work across healthcare software to get real work done.

Healthcare teams need to piece together information from the EHR, hospital policies, scheduling systems, and payer portals to deliver care and manage operations. With ChatGPT for Healthcare, we’re bringing the tools teams already use and the medical evidence they need into one platform to help them spend less time navigating systems and more time caring for patients.

Today, we’re sharing advances in computer use that help AI agents carry out multi-step work across existing healthcare software. We’re also improving how trusted clinical search finds, evaluates, and cites medical evidence. A new healthcare model configuration in the Responses API lets developers build trusted clinical search into their own applications. And we’re expanding our healthcare plugin ecosystem with more than 20 new plugins.

Together, these capabilities help healthcare teams find the information they need, make decisions grounded in medical evidence, and carry out next steps across the systems they already use.

Organizations often need to move information between disconnected systems to prepare documentation, coordinate care, and complete administrative tasks. Computer-use agents can help with these steps by navigating the software that teams already use: reading screens, clicking, typing, and moving between applications.

Today, we’re sharing advances in computer-use agents for healthcare, including more capable, safe, and affordable models for clinical and administrative workflows, and access controls and audit logs for secure deployments. We’re also sharing our work with healthcare organizations that are deploying agents, including Abridge, Ambience, Cigna Healthcare, and CVS Health, to process referrals, move documents between systems, and bring together the information care teams need. In the demo below, a clinician uses Voice in the ChatGPT app to ask for help following up on an MRI request. The agent reviews the chart and drafts an order and patient reply for review.

Healthcare organizations can start with a workflow that spans existing applications, set which applications agents can access, and establish clear controls for which steps require human review. To support HIPAA-compliant workflows involving protected health information, organizations must use eligible services covered by their BAA with OpenAI, apply required security and retention settings, and extend protections to connected systems. Content shared with ChatGPT for Healthcare is not used to train models.

Read more about our computer use research, customer stories, and demonstrations in [<u>Advancing computer-use agents for healthcare teams</u>](https://openai.com/index/advancing-computer-use-for-healthcare-teams/).

We’re improving trusted clinical search in ChatGPT for Healthcare and ChatGPT for Clinicians, including how ChatGPT finds, evaluates, and cites medical evidence. These updates help clinicians connect relevant evidence to clinical questions and translate it into practical next steps, with citations they can inspect.

To measure the impact of these updates, in a blind evaluation, physicians reviewed responses to real-world clinical questions across multiple specialties, including multi-turn conversations. In over 1300 reviews, physicians rated the updated experience more highly across all eight dimensions evaluated, including factual correctness, safety, actionability, and source authoritativeness.

Developers can now bring cited medical evidence into their applications with a healthcare configuration of select OpenAI models, including GPT‑6.2 Astra and GPT‑6.2 Sol. Available through the Responses API today, the configuration pairs the models with a harness tailored to clinical questions and trusted clinical search.

GPT‑6.2 Astra with the healthcare configuration ranked first among the systems we evaluated on HealthBench Professional, a benchmark of 525 challenging tasks written by physicians to test how well AI can answer questions about patient care, draft clinical documentation, and synthesize medical evidence. It earned a length-adjusted score of 74.4%, 6.3 percentage points ahead of the highest-scoring non-OpenAI system, Claude Fable 5.2 with web search.

*All model configurations have web search enabled and are evaluated at their highest reasoning effort.*

During a visit, clinicians rely on rapid point-of-care responses. On HealthBench Professional, GPT‑6.2 Astra configured for healthcare delivered higher-quality responses in an average of 23 seconds, compared with nearly three minutes for the same model using general-purpose web search even when using its highest reasoning setting.

For developers deploying these tools at scale, cost per response matters too. In a separate comparison on the same benchmark, Astra with the healthcare configuration scored higher than Claude Fable 5.2 with web search at less than half the API cost per scored response ($1.37 vs. $2.90), with both systems at their highest reasoning settings.

Customers are already seeing the value of building with the new model configuration.

The healthcare configuration builds on the API’s existing privacy and data controls. Organizations can support HIPAA-compliant workflows with an applicable Business Associate Agreement with OpenAI.

We’re expanding our healthcare plugin ecosystem with more than 20 new healthcare plugins from leading companies across clinical care, care coordination, and business operations. All of these are available today in ChatGPT for Healthcare, including through [<u>ChartGPT, which brings ChatGPT into the EHR workflow</u>](https://openai.com/index/chatgpt-connects-health-records-and-healthcare-sources/).

- [Aiva](https://openai.com/business/plugins/aiva/)
- [Amion(opens in a new window)](https://chatgpt.com/plugins/plugin_asdk_app_6af39f72cef08191855e214a5b4d1594)
- [Assort Health](https://openai.com/business/plugins/assort-health/)
- [Availity Extend](https://openai.com/business/plugins/availity-extend/)![](https://images.ctfassets.net/kftzwdyauwt9/5llPzdEuwhYcAuayOlB7It/ee612f7b357a18926097e7d3eda2c01d/availity-extend-logo.png) ![](https://images.ctfassets.net/kftzwdyauwt9/5llPzdEuwhYcAuayOlB7It/ee612f7b357a18926097e7d3eda2c01d/availity-extend-logo.png)
- [Elation Health](https://openai.com/business/plugins/elation-health/)
- [EliseAI Healthcare(opens in a new window)](https://chatgpt.com/plugins/plugin_asdk_app_6b00a78c109c81918c55f4777879336d)![EliseAI Healthcare logo](https://images.ctfassets.net/kftzwdyauwt9/3p5yNjtbIvko9nIEPErOAI/f22f28f17413f23b7830c3c84db73eb3/eliseai-healthcare-app-logo.png?w=3840&q=90&fm=webp)
- [Ferry](https://openai.com/business/plugins/ferry-health/)
- [IMO Health MCP Server](https://openai.com/business/plugins/imo-health/)
- [Infinitus Relay(opens in a new window)](https://chatgpt.com/plugins/plugin_asdk_app_6aefb615613c819198786b8c6f4c6903)
- [K Health](https://openai.com/business/plugins/kmed/)
- [Luma Health](https://openai.com/business/plugins/luma-health/)
- [Metriport(opens in a new window)](https://chatgpt.com/plugins/plugin_asdk_app_6aebce060d00819184990d15dacdbad9)![Metriport logo](https://images.ctfassets.net/kftzwdyauwt9/health-logo-3JV7VVkTzeXfdaZ3MQ4TFG-light-ad24af94c955/9d2ad9d561fd055c5b5305ae1dcd7411/metriport-brand-logo.png?w=3840&q=90&fm=webp)
- [Notable Integration Specs](https://openai.com/business/plugins/notable-integration-specs/)
- [Oracle HDI Overview](https://openai.com/business/plugins/oracle-hdi-overview/)
- [PenguinAI Medical Coding](https://openai.com/business/plugins/penguinai/)
- [Photon](https://openai.com/business/plugins/photon/)
- [Redox(opens in a new window)](https://chatgpt.com/plugins/plugin_asdk_app_6ad104f323cc8191a9f922cebe9fa55b)
- [Stedi](https://openai.com/business/plugins/stedi/)
- [Subsalt](https://openai.com/business/plugins/subsalt/)
- [Trizetto(opens in a new window)](https://chatgpt.com/plugins/plugin_asdk_app_6ac97509b3ac819181d44d72c9dfa299)![Trizetto logo](https://images.ctfassets.net/kftzwdyauwt9/health-logo-1j4afzxZdaMVNvn8iuX8LC-light-646b2bf6bfbd/823d2a537867971a74e85d3fdae8e446/trizetto-brand-logo.png?w=3840&q=90&fm=webp)
- [Turquoise](https://openai.com/business/plugins/turquoise-health/)
- [UpToDate Expert AI](https://openai.com/business/plugins/uptodate-expert-ai/)


These plugins let teams bring more of their work into the same conversation: reviewing patient records and hospital protocols, preparing prescriptions for clinician review, coordinating patient outreach, checking insurance eligibility, and analyzing healthcare costs and operational performance.

See how healthcare teams can use these plugins together in ChatGPT.

### Care coordinator | Resolve barriers before the visit

Use Luma Health to find tomorrow’s appointments that still need confirmation, then check those patients’ insurance eligibility with TriZetto. Build a call list showing what I need to confirm or resolve with each patient before their visit.

### Primary care physician | Follow up after a hospital stay

My patient was hospitalized elsewhere for heart failure - find the discharge summary using Metriport. Which medications changed? What follow-up monitoring does UpToDate recommend for those changes? Link me to both sources.

### Inpatient nurse | Navigate complex care

I’m admitting a patient who uses their own insulin pump, and the admitting team has requested endocrinology input. Pull up our hospital’s inpatient pump policy in AIVA, including required nursing checks and documentation, and use Amion to find the covering endocrinologist and how to reach them.

### Care navigator | Compare two sites for an MRI

My patient can get a knee MRI without contrast at either of these two hospitals. Use IMO Health to identify the matching procedure code, check their insurance eligibility and benefits in Stedi, then show me their plan’s negotiated rate for that code at each hospital using Turquoise Health. Also identify any additional information needed to estimate what the patient would owe.

### Referral manager | Review referrals and scheduling follow-ups

For our weekly referral review, use Assort Health to summarize referral volume, conversion trends, and our main referring practices. Use Ferry Health to show appointment tasks by status and link to those awaiting follow-up. Put the referral trends and outstanding scheduling work into a brief my team can use to prioritize patient follow-up.

### Care coordinator | Resolve barriers before the visit

Use Luma Health to find tomorrow’s appointments that still need confirmation, then check those patients’ insurance eligibility with TriZetto. Build a call list showing what I need to confirm or resolve with each patient before their visit.

### Primary care physician | Follow up after a hospital stay

My patient was hospitalized elsewhere for heart failure - find the discharge summary using Metriport. Which medications changed? What follow-up monitoring does UpToDate recommend for those changes? Link me to both sources.

### Inpatient nurse | Navigate complex care

I’m admitting a patient who uses their own insulin pump, and the admitting team has requested endocrinology input. Pull up our hospital’s inpatient pump policy in AIVA, including required nursing checks and documentation, and use Amion to find the covering endocrinologist and how to reach them.

### Care navigator | Compare two sites for an MRI

My patient can get a knee MRI without contrast at either of these two hospitals. Use IMO Health to identify the matching procedure code, check their insurance eligibility and benefits in Stedi, then show me their plan’s negotiated rate for that code at each hospital using Turquoise Health. Also identify any additional information needed to estimate what the patient would owe.

### Referral manager | Review referrals and scheduling follow-ups

For our weekly referral review, use Assort Health to summarize referral volume, conversion trends, and our main referring practices. Use Ferry Health to show appointment tasks by status and link to those awaiting follow-up. Put the referral trends and outstanding scheduling work into a brief my team can use to prioritize patient follow-up.

The new plugins join ChatGPT’s broader ecosystem of plugins supporting work across industries, from [<u>healthcare data and research</u>](https://openai.com/index/chatgpt-connects-health-records-and-healthcare-sources/) to documents, presentations, and software development.

With our plugin partners, we’re making it easier for care teams to bring clinical evidence, patient information, and their everyday tools into ChatGPT. We’re continuing to invest in this ecosystem and inviting more healthcare companies to build with us.

ChatGPT for Healthcare supports clinical, research, and administrative teams in a governed workspace. ChatGPT for Clinicians is free for eligible, verified clinicians in the U.S. to review medical evidence and prepare clinical documentation. Both products offer customers a Business Associate Agreement (BAA) with OpenAI to support HIPAA-compliant workflows.

- **ChatGPT for Healthcare customers**: Computer-use agents in ChatGPT Work and Codex and improved trusted clinical search are available today, subject to workspace settings. Ask your workspace administrator to enable new healthcare plugins.
- **Individual clinicians**: Computer-use agents in ChatGPT Work and Codex and improved trusted clinical search are available today. Select plugins are also available. [<u>To get started, sign up for a free ChatGPT for Clinicians account</u>(opens in a new window)](https://chatgpt.com/plans/clinicians/).
- **Developers**: Computer-use agent capability is available in the OpenAI API for Healthcare, ChatGPT Work, and Codex. [Contact our sales team](https://openai.com/contact-sales/) to discuss using these capabilities in your clinical and administrative workflows. The healthcare model configuration is available today as part of the OpenAI API for Healthcare.
- **Plugin ecosystem partners:** If you are interested in joining our plugin ecosystem, [register here](https://openai.com/form/healthcare-plugin-interest/).

To purchase ChatGPT for Healthcare directly or through an AWS Marketplace private offer, [<u>contact our sales team</u>](https://openai.com/contact-sales/).

## Author

## Keep reading

[View all](https://openai.com/news/)
