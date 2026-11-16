# What Google Cloud, G Suite and Chrome customers need to know about the industry-wide CPU vulnerability

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/what-google-cloud-g-suite-and-chrome-customers-need-know-about-industry-wide-cpu-vulnerability

# What Google Cloud, G Suite and Chrome customers need to know about the industry-wide CPU vulnerability

Last year, Google’s Project Zero security team [discovered](https://googleprojectzero.blogspot.com/2018/01/reading-privileged-memory-with-side.html) a vulnerability affecting modern microprocessors. Since then, Google engineering teams have been working to protect our customers from the vulnerability across the entire suite of Google products, including Google Cloud Platform (GCP), G Suite applications, and the Google Chrome and Chrome OS products. We also collaborated with hardware and software manufacturers across the industry to help protect their users and the broader web.

All G Suite applications have already been updated to prevent all known attack vectors. G Suite customers and users do not need to take any action to be protected from the vulnerability.

GCP has already been updated to prevent all known vulnerabilities. Google Cloud is architected in a manner that enables us to update the environment while providing operational continuity for our customers. We used our VM Live Migration technology to perform the updates with no user impact, no forced maintenance windows and no required restarts.

Customers who use their own operating systems with GCP services may need to apply additional updates to their images; please refer to the GCP section of the [Google Security blog post](https://security.googleblog.com/2018/01/todays-cpu-vulnerability-what-you-need.html) concerning this vulnerability for additional details. As more updates become available, they will be tracked on the the [Compute Engine Security Bulletins](https://cloud.google.com/compute/docs/security-bulletins) page.

Finally, customers using Chrome browser—including for G Suite or GCP—can take advantage of Site Isolation as [an additional hardening feature](https://www.blog.google/topics/connected-workspaces/security-enhancements-and-more-enterprise-chrome-browser-customers/) across desktop platforms, including Chrome OS. Customers can [turn on Site Isolation](https://support.google.com/chrome/a/answer/7581529) for a specific set of websites, or all websites.

The [Google Security blog](https://security.googleblog.com/2018/01/todays-cpu-vulnerability-what-you-need.html) includes more detailed information about this vulnerability and mitigations across all Google products.
