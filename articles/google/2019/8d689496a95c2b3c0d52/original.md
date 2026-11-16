# Tools to help healthcare providers deliver better care

Source: https://blog.google/innovation-and-ai/technology/health/google-health-provider-tools-launch

# Tools to help healthcare providers deliver better care

There has been a lot of interest around our collaboration with [Ascension](https://healthcare.ascension.org/). As a physician, I understand. Health is incredibly personal, and your health information should be private to you and the people providing your care.

That’s why I want to clarify what our teams are doing, why we’re doing it, and how it will help your healthcare providers—and you.

Doctors and nurses love caring for patients, but aren’t always equipped with the tools they need to thrive in their mission. We have all seen headlines like "[Why doctors hate their computers](https://www.newyorker.com/magazine/2018/11/12/why-doctors-hate-their-computers)," with complaints about having to use "[a disconnected patchwork](https://khn.org/news/death-by-a-thousand-clicks/)" that makes finding critical health information like finding [a needle in the haystack](https://www.statnews.com/2019/10/31/emr-changed-doctor-patient-duet-into-menage-a-trois/). The average U.S. health system has [18](https://www.healthcareitnews.com/news/why-ehr-data-interoperability-such-mess-3-charts) electronic medical record systems, and our doctors and nurses feel like they are "[data clerks](https://www.amazon.com/Digital-Doctor-Hope-Medicines-Computer/dp/1260019608)" rather than healers.

Google has spent two decades on similar problems for consumers, building products such as Search, Translate and Gmail, and we believe we can adapt our technology to help. That’s why we’re building an intelligent suite of tools to help doctors, nurses, and other providers take better care of patients, leveraging our expertise in organizing information.

One of those tools aims to make health records more useful, more accessible and more searchable by pulling them into a single, easy-to-use interface for doctors. I mentioned this during my presentation last month at the [HLTH Conference](https://www.youtube.com/watch?v=21A1CdmFcwE&feature=youtu.be). Ascension is the first partner where we are working with the frontline staff to pilot this tool.

This effort is challenging. Health information is incredibly complex—there are misspellings, different ways of saying the same thing, handwritten scribbles, and [faxes](https://www.vox.com/health-care/2017/10/30/16228054/american-medical-system-fax-machines-why). Healthcare IT systems also don’t talk well to each other and this keeps doctors and nurses from taking the best possible care of you.

Policymakers and regulators across the world (e.g., [CMS](https://www.cms.gov/newsroom/press-releases/speech-remarks-administrator-seema-verma-2019-himss-conference), [HHS](https://www.hhs.gov/about/news/2019/04/19/hhs-announces-next-steps-in-advancing-interoperability-of-health-information.html), the [NHS](https://www.england.nhs.uk/digitaltechnology/connecteddigitalsystems/interoperability/), and [EC](https://ec.europa.eu/digital-single-market/en/interoperability-standardisation-connecting-ehealth-services)[)](https://www.healthit.gov/topic/interoperability) have called this out as an important issue. We’ve [committed to help](https://cloud.google.com/blog/topics/inside-google-cloud/apis-take-root-as-the-path-for-healthcare-interoperability), and it’s why we built this system on [interoperable standards](https://www.hl7.org/fhir/overview.html).

To deliver such a tool to providers, the system must operate on patients' records. This is what people have been asking about in the context of our Ascension partnership, and why we want to clarify how we handle that data.

As we noted [in an earlier post](https://cloud.google.com/blog/topics/inside-google-cloud/our-partnership-with-ascension), our work adheres to strict regulations on handling patient data, and our [Business Associate Agreement](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html) with Ascension ensures their patient data cannot be used for any other purpose than for providing our services—this means it’s never used for advertising. We’ve also [published a white paper](https://services.google.com/fh/files/misc/google_security_wp.pdf) around how customer data is encrypted and isolated in the cloud.

To ensure that our tools are safe for Ascension doctors and nurses treating real patients, members of our team might come into contact with identifiable patient data. Because of this, we have strict controls for the limited Google employees who handle such data:

- We develop and test our system on synthetic (fake) data and openly available datasets.
- To configure, test, tune and maintain the service in a clinical setting, a limited number of screened and qualified Google staff may be exposed to real data. These staff undergo HIPAA and medical ethics training, and are individually and explicitly approved by Ascension for a limited time.
- We have technical controls to further enhance data privacy. Data is accessible in a strictly controlled environment with audit trails—these controls are designed to prevent the data from leaving this environment and access to patient data is monitored and auditable.
- We will further prioritize the development of technology that reduces the number of engineers that need access to patient data (similar to our external redaction [technology](https://cloud.google.com/dlp/)).
- We also participate in external certifications, like [ISO 27001](https://cloud.google.com/security/compliance/iso-27001/), where independent third-party auditors come and check our processes, including information security controls for these tools.

I graduated from medical school in 1989. I've seen tremendous progress in healthcare over the ensuing decades, but this progress has also brought with it challenges of information overload that have taken doctors’ and nurses’ attentions away from the patients they are called to serve. I believe technology has a major role to play in reversing this trend, while also improving how care is delivered in ways that can save lives.
