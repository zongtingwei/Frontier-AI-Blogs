# Helping developers build safer AI experiences for teens

Source: https://openai.com/index/teen-safety-policies-gpt-oss-safeguard

# Helping developers build safer AI experiences for teens

Introducing a set of teen safety policies formatted as prompts for gpt-oss-safeguard

Today, we’re releasing prompt-based [<u>safety policies</u>(opens in a new window)](https://github.com/openai/teen-safety-policy-pack) to help developers create age-appropriate protections for teens. Built to work with our open-weight safety model, [<u>gpt-oss-safeguard</u>(opens in a new window)](https://huggingface.co/openai/gpt-oss-safeguard-20b), these policies simplify how developers turn safety requirements into usable classifiers for real-world systems.

We released open weight models to democratize access to powerful AI and support broad innovation. At the same time, we believe safety and innovation go hand in hand, and that developers should have access to capable models as well as the tools and policies to deploy them safely and responsibly. We developed these policies to support developers in their safety efforts to protect young users, with input from trusted external organizations including [<u>Common Sense Media</u>(opens in a new window)](https://www.commonsensemedia.org) and [<u>everyone.ai</u>(opens in a new window)](http://everyone.ai).

We recognize that teens and adults have different needs, and that teens need additional protections. These policies are designed to help developers account for those differences and build experiences that are both empowering and appropriate for younger users.

We have long been committed to building AI that expands opportunities for young people while keeping them safe. As part of this work, we updated our [<u>Model Spec</u>(opens in a new window)](https://model-spec.openai.com/2025-12-18.html)—the guidelines that define the intended behavior of OpenAI’s models—to include [<u>Under-18 (U18) principles</u>(opens in a new window)](https://model-spec.openai.com/2025-12-18.html#chatgpt_u18), and introduced product-level safeguards such as [<u>parental controls</u>](https://openai.com/index/introducing-parental-controls/) and [<u>age prediction</u>](https://openai.com/index/our-approach-to-age-prediction/) to better protect younger users. We have also called for industry-wide protections through our [<u>Teen Safety Blueprint</u>](https://openai.com/index/introducing-the-teen-safety-blueprint/).

Today’s release builds on that foundation. We’re making these safety policies available to developers to support them in deploying safety protections for teens and helping democratize access across the open weights ecosystem.

While safety classifiers like gpt-oss-safeguard can detect harmful content, they depend on clear definitions of what that content is. In practice, one of the biggest challenges developers face is defining policies that accurately capture teen-specific risks and can be consistently applied in real systems. 

Even experienced teams often struggle to translate high-level safety goals into precise, operational rules, especially since it requires both subject matter expertise and deep AI knowledge. This can lead to gaps in protection, inconsistent enforcement, or overly broad filtering. Clear, well-scoped policies are a critical foundation for effective safety systems.

To address this challenge, we are releasing a set of [<u>safety policies</u>(opens in a new window)](https://github.com/openai/teen-safety-policy-pack), tailored to common risks faced by teens and informed by careful review of existing research about teens’ unique developmental differences. These policies are structured as prompts that can be directly used with [<u>gpt-oss-safeguard</u>(opens in a new window)](https://huggingface.co/openai/gpt-oss-safeguard-20b) and other reasoning models, enabling developers to more easily apply consistent safety standards across their systems.

The initial release includes policies covering:

- Graphic violent content
- Graphic sexual content
- Harmful body ideals and behaviors
- Dangerous activities and challenges
- Romantic or violent roleplay
- Age-restricted goods and services

These policies can be used for real-time content filtering, as well as offline analysis of user-generated content.

By structuring policies as prompts, developers can more easily integrate them into existing workflows, adapt them to their use cases, and iterate over time.

![Diagram depicting teen safety policy categories and teen-related content feeding into a GPT-OSS safeguard system, which produces policy decisions informed by internal reasoning.](https://images.ctfassets.net/kftzwdyauwt9/tpc83mGxV22vPETJsE3DO/998e3a19c99a6dc13bb285282a4dd583/Translating_safety_policies_into_enforceable_safeguards.png?w=3840&q=90&fm=webp)

We worked with external organizations including [<u>Common Sense Media</u>(opens in a new window)](https://www.commonsensemedia.org) and [<u>everyone.ai</u>(opens in a new window)](http://everyone.ai) to inform the development of these policies. Their expertise helped shape the scope of content to cover, strengthen the structure of the prompts, and refine the edge cases to consider when evaluating them.

This work reflects an ongoing effort to collaborate with experts and the broader ecosystem to improve how AI systems support young people.

*“One of the biggest gaps in AI safety for teens has been the lack of clear, operational policies that developers can build from. Many times, developers are starting from scratch. These prompt-based policies help set a meaningful safety floor across the ecosystem, and because they're released as open source, they can be adapted and improved over time. We're encouraged to see this kind of infrastructure being made available broadly, and we hope it catalyzes more shared youth-safety starting points across the industry.”* 

—**Robbie Torney, Head of AI & Digital Assessments, Common Sense Media**

*“Efforts like this that make youth safety policies more operational are valuable because they help translate expert knowledge into guidance that can be used in real systems. Content policies are an important first step, and they also open the door to broader work on how model behavior can shape youth-relevant risks over time. Inspired by this work and our own research, everyone.ai*(opens in a new window) *has also created an initial behavioral policy focused on risks like exclusivity and overreliance."*

*—***Dr. Mathilde Cerioli, Chief Scientist at everyone.AI**

The policies are intended as a starting point, not as a comprehensive or final definition or guarantee of teen safety. Each application has unique risks, audiences and contexts, and developers are best positioned to understand the risks that their products and AI integrations may present. We strongly encourage developers to adapt and extend these policies based on their specific needs and combine them with other safeguards such as product design decisions, user controls, teen-friendly transparency, monitoring systems and thoughtful, age-appropriate responses.

We believe a layered [<u>defense in depth</u>](https://openai.com/safety/how-we-think-about-safety-alignment/#defense-in-depth) approach is essential to building safer AI systems. These policies draw from our internal experience, but they do not reflect the full extent of OpenAI’s internal policies or safeguards.

We are releasing these policies as open source through the [<u>ROOST Model Community</u>(opens in a new window)](https://github.com/roostorg/model-community) to encourage collaboration and iteration. To contribute, provide feedback, or share additional teen safety policies, visit the <u>RMC GitHub repository.</u>(opens in a new window)

Developers and organizations can adapt these policies to their specific applications, translate them into different languages, and extend them to cover additional risk areas. Over time, we hope this contributes to a more robust and shared foundation for implementing safety policies in AI systems.

To get started with gpt-oss-safeguard, download it from [<u>Hugging Face</u>(opens in a new window)](https://huggingface.co/collections/openai/gpt-oss-safeguard).

## Keep reading

[View all](https://openai.com/news/)
