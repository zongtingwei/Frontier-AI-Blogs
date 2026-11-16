# Extending Trusted Types to Gmail

Source: https://workspaceupdates.googleblog.com/2024/01/extending-trusted-types-to-gmail.html

### What’s changing

[Last year,](https://workspaceupdates.googleblog.com/2023/02/trusted-types-in-google-workspace.html)we improved the client-side security of Google Docs, Sheets, Slides, Forms, Sites, Drawings, Drive, and Calendar with

[Trusted Types](https://web.dev/trusted-types/). This browser-based runtime feature limits the uses of

[Document Object Model](https://www.w3.org/TR/trusted-types/#injection-sinks)(DOM) APIs that are used by the apps listed above or third-party extensions. Trusted Types also reduce the possibility of Document Object Model Cross Site Scripting (

[DOM XSS](https://owasp.org/www-community/attacks/DOM_Based_XSS)), which continues to be one of the most critical threats to web security.

DOM XSS occurs when a cyber attacker injects malicious code into a web page, which can then be executed by the victim's browser. This can allow the cyber attacker to steal cookies, hijack sessions, and even take control of the victim's computer.

To defend against this, we’re excited to announce the expansion of Trusted Types to Gmail. This will provide a defense against DOM XSS and further enhances our advanced data protection controls to keep users and data safe across more of the apps they use everyday.

### Who’s impacted

Developers (relying on any Chrome extensions that modify DOM APIs.)

### Additional details

This new enforcement mode will require third-party extensions to use [typed objects instead of strings](https://web.dev/trusted-types/#fix-the-violations) when assigning values to DOM APIs. Once Trusted Types are fully enforced, the Trusted Types directive will be present in the Content Security Policy (CSP) header:

*Content-Security-Policy: require-trusted-types-for 'script';report-uri https://mail.google.com/mail/cspreport*

### Getting started

- **Admins:** There is no admin control for this feature.
- **Developers:** 
- To make code Trusted Types compliant, signal to the browser that data being used within the context of these DOM APIs is trustworthy by creating a Trusted Type special object.
- There are several ways to be Trusted Types compliant, such as [removing the offending code](https://web.dev/articles/trusted-types#rewrite_the_offending_code), using a library (such as [safevalues](https://github.com/google/safevalues) or [DOMPurify](https://github.com/cure53/DOMPurify#what-about-dompurify-and-trusted-types)), or [creating a Trusted Types policy](https://web.dev/articles/trusted-types#create_a_trusted_type_policy). To ensure a seamless experience for users, we recommend employing these techniques before Trusted Types enforcement is rolled out. Failure to make code Trusted Types compliant may cause feature breakages for third-party extensions as their DOM manipulations will be blocked by the browser.
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Extended rollout (potentially longer than 15 days for feature visibility) starting on February 12, 2024
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout (up to 15 days for feature visibility) starting on March 11, 2024

### Availability

- Available to all Google Workspace customers and users with personal Google Accounts
