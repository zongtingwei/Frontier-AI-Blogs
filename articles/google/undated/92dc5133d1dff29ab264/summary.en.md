---
article_id: 92dc5133d1dff29ab264
source_content_hash: 70b1fc496c2b2578490266d804cfaebd3676187f4eb8efea3bbf981574a7a3af
source_summary_hash: bc0273a2267ed46a94adb07a59d5678b69aa90b6239ef56ed61e31b9da303f2f
generated_at: '2026-11-16T15:51:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google observed 97 zero-day vulnerabilities exploited in-the-wild in
  2023, over 50 percent more than 2022
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 5fb8a5fc5e0767c1a3847c7df3a4af48c25b8b17e11d5c304bfe9a4b9870c727
---

# We're All in this Together: A Year in Review of Zero-Days Exploited In-the-Wild in 2023

Google TAG and Mandiant's first joint annual review counted 97 zero-days exploited in the wild in 2023, up more than 50% from 62 in 2022 but below the 2021 record of 106. Sixty-one targeted end-user platforms and products (mobile devices, operating systems, browsers, and applications), while 36 targeted enterprise technologies such as security software and appliances, up 64% year-over-year and driven mainly by exploitation of products from vendors like Barracuda, Cisco, Ivanti, and Trend Micro. Key findings: vendor mitigations showed effect (Chrome saw no in-the-wild use-after-free zero-day for the first time; Apple Lockdown Mode blocks most iOS exploit chains), third-party components like libvpx (CVE-2023-4863, CVE-2023-41064, CVE-2023-5217) became a major attack surface, commercial surveillance vendors accounted for 75% (13/17) of known zero-days against Google products and Android and over 60% of the 37 browser and mobile zero-days, PRC-backed actors exploited 12 zero-days (up from 7 in 2022), the most of any attributed country including UNC4841's use of two Barracuda ESG flaws and UNC3886's use of Fortinet and VMware flaws, and financially motivated actors accounted for 10 zero-days (~17%), including FIN11's three and four ransomware families' four (a Nokoyawa-linked group exploiting CVE-2023-28252 and CVE-2023-23376, Akira and LockBit each using CVE-2023-20269, and Magniber exploiting the SmartScreen bypass CVE-2023-24880).

## Practical use

Useful for understanding the overall scale, platform distribution, and threat actor landscape of 2023 in-the-wild zero-day exploitation, for assessing the real-world effectiveness of vendor mitigations (MiraclePtr, Lockdown Mode, V8 heap sandbox, MTE), and for informing enterprise security product selection and patch response. The report recommends high-risk users enable iOS Lockdown Mode, Pixel 8's MTE, Chrome HTTPS-First mode, and disable the V8 optimizer.

## Evidence and limitations

Data come from Google TAG and Mandiant's own research, incident investigations, and credible public sources, were deduplicated by the teams, and are not directly comparable to prior years' figures; attribution and motivation rest on analysis, with motivation attributed for only 58 of the vulnerabilities and many still unattributed. Historical counts may be revised with later forensics, and the report reflects Google's single observation vantage point rather than all in-the-wild exploitation.

[Source](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/Year_in_Review_of_ZeroDays.pdf)
