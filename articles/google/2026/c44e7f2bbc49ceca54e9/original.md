# Quantum frontiers may be closer than they appear

Source: https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline

# Quantum frontiers may be closer than they appear

![A lock and key in front of a web](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/post-quantum_cryptography_migrati.width-200.format-webp.webp) 

**Update, December 4:** Following [our joint statement](https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/) supporting new U.S. government guidance on post-quantum cryptography, Google Cloud provided an update on the current state and how to prepare now. [Read more on the Google Cloud blog](https://cloud.google.com/blog/products/identity-security/moving-to-post-quantum-cryptography-how-enterprises-can-prepare-now?e=48754805).

Google’s introducing a 2029 timeline to secure the quantum era with post-quantum cryptography (PQC) migration.

Last month, [we called to secure the quantum era](https://blog.google/innovation-and-ai/technology/safety-security/the-quantum-era-is-coming-are-we-ready-to-secure-it/) before a future quantum computer can break current encryption. This new timeline reflects migration needs for the PQC era in light of progress on quantum computing [hardware development](https://blog.google/innovation-and-ai/technology/research/google-willow-quantum-chip/), [quantum error correction](https://www.nature.com/articles/s41586-024-08449-y), and [quantum factoring resource estimates](https://security.googleblog.com/2025/05/tracking-cost-of-quantum-factori.html).

As a pioneer in both quantum and PQC, it’s our responsibility to lead by example and share an ambitious timeline. By doing this, we hope to provide the clarity and urgency needed to accelerate digital transitions not only for Google, but also across the industry.

Quantum computers will pose a significant threat to current cryptographic standards, and specifically to encryption and digital signatures. The threat to encryption is relevant today with [store-now-decrypt-later attacks](https://security.googleblog.com/2024/08/post-quantum-cryptography-standards.html), while digital signatures are a future threat that require the transition to PQC prior to a Cryptographically Relevant Quantum Computer (CRQC). That’s why we’ve adjusted our [threat model](https://bughunters.google.com/blog/googles-threat-model-for-post-quantum-cryptography) to prioritize PQC migration for authentication services — an important component of online security and digital signature migrations. We recommend that other engineering teams follow suit.

As an example of our ongoing PQC commitments, [Android 17 is integrating PQC digital signature protection using ML-DSA](http://security.googleblog.com/2026/03/post-quantum-cryptography-in-android.html) in alignment with the National Institute of Standards and Technology (NIST). This continues to put advanced PQC technology directly into the hands of our customers, building on our [Google Chrome support for PQC](https://cloud.google.com/security/resources/post-quantum-cryptography?e=48754805), [providing PQC solutions in Cloud](https://cloud.google.com/blog/products/identity-security/how-were-helping-customers-prepare-for-a-quantum-safe-future?e=48754805) and [insights and guidance for leaders](https://cloud.google.com/blog/products/identity-security/why-google-now-uses-post-quantum-cryptography-for-internal-comms) on their PQC Journey.

Stay tuned for more updates on our [PQC transition](https://cloud.google.com/security/resources/post-quantum-cryptography?e=48754805).
