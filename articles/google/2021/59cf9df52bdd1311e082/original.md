# Improving email security with BIMI 

Source: https://workspaceupdates.googleblog.com/2021/07/BIMI-support-across-gmail.html

### What’s changing

In July 2020, we announced a pilot for [Brand Indicators for Message Identification (BIMI) in Gmail](https://cloud.google.com/blog/products/g-suite/gsuite-security-updates-for-gmail-meet-chat-and-admin). Starting today, Gmail announces general availability of BIMI support across Gmail.

BIMI aims to increase the adoption of strong authentication in the email ecosystem for those who have implemented [Domain-based Message Authentication, Reporting, and Conformance (DMARC)](https://support.google.com/a/answer/2466580). For senders that have adopted DMARC and have validated their imagery, Gmail will display the validated logos in the avatar slots, increasing confidence in the source of emails for recipients.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgBaWJD4wxAX-SNFtiOSL1PR5lyg1A0bRM_IL0ni9qzuXVflfhwrPV6rm6HrS98hlNdLvjMskAKE6DUDw7v30sg7eKPhyphenhyphenfeQcsrUXFOJeLBbQ9022ptN6-8MGUmo84glsEJ2WNtcxxY1AQ/s320/1.gif)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiViva_4q3XsdXZRY2rddBFoI2-D0aI-fJ0Wyr_mJRW9CY6vgI_MH2rA45fKgBO6xciNK0_jGHyMbwBxA2-qgQFfCOFyQlY7nE3SxkFvpHicPikbh6ymzXOSxPMU62PcV8FsdGc2xtXhz8/w640-h400/2.gif)


*Before and after BIMI: Validated logos display on authenticated emails.*

See below for more information, as well as the [Cloud Blog](https://cloud.google.com/blog/products/identity-security/bringing-bimi-to-gmail-in-google-workspace) for more information on BIMI for Gmail.

### Who’s impacted

Admins

### Why it matters

BIMI promotes another layer of security to Gmail by requiring strong authentication and verification of logos before they’re displayed in the Gmail avatar slot. Strong authentication increases confidence in the source of emails and provides recipients with a more immersive experience. Further, this helps email security systems filter spoofed, phishing emails from legitimate messages.

### Getting started

- **Admins:**
- To learn more about BIMI and see the latest news, visit the [working group’s website](https://bimigroup.org/).
- To take advantage of BIMI for your outgoing emails to Gmail and other platforms, ensure that your organization has adopted [DMARC](https://support.google.com/a/answer/2466580), and that you have validated your logo with a VMC, issued by a Certification Authority such as Entrust or DigiCert.
- Visit the Help Center to learn more about [setting up BIMI](https://support.google.com/a/topic/10911234).
- **End users**: No action required.

### Availability

- Available to all Google Workspace customers, as well as G Suite Basic and Business customers
