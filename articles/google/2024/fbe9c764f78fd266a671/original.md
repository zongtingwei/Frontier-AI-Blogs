# Protect sensitive admin actions with multi-party approvals

Source: https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html

*This announcement was part of[Google Cloud Next ‘24](https://cloud.withgoogle.com/next). Visit the [Workspace Blog](https://workspace.google.com/blog/product-announcements/new-generative-ai-and-security-innovations) to learn more about the next wave of innovations in Workspace, including enhancements to Gemini for Google Workspace.*

### What’s changing

To protect our customers from malicious actors taking sensitive admin actions, we’re launching multi-party approvals where one admin must approve certain sensitive actions initiated by another. Multi-party approvals will be required for the following settings:

- 2-Step verification
- Account recovery
- Advanced Protection
- Google session control
- Login Challenges
- [Passwordless](https://support.google.com/a/answer/13529161) (beta)

This feature is available for eligible Workspace customers with multiple super admin accounts — see the “Getting started” section below for more information.

### Who’s impacted

Admins

### Why it’s important

Multi-party approvals adds an extra layer of security for sensitive actions taken in the Admin console by ensuring no sensitive action happens in a silo and, most importantly, helps prevent unauthorized or accidental changes from being made. This added layer of approval helps ensure actions are being taken appropriately and not too broadly or too often. Additionally, this is more convenient for admins because the action is executed automatically after approval and the requester doesn’t need to take additional action. Multi-party approvals makes super admins aware of what changes are being attempted and gives them the opportunity to accept or reject these sensitive actions.

Outlined below is an example of the feature in action, in this case there is an attempt to make a change to 2-step verification policies:

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg1oCTvhFa4sWuBrJmTw0VyBusWnXY0n8-RZagmi6Cxad9ig8f3DpAbDvP-A0dGJHlPinfOV5Bgl4DsksPY8CeVt0b1XBaUSGy7IL22_RAwcnk2lLUS9G6OC7yXWybqPTKUfxjtPG-tTRSqwCCTn5PZxzl9NArTdh4UDziJr95NWLD_YA6HIAlAVxRYfKk/s320/MPA1.png)

*When 2-step verification changes are attempted, admins will be required to submit the change to a super admin for approval.*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhzoNn3haeMCmelSizoXJ5xCQDoezdk4boJEovrZ0qa28T6hAaduyVckotOIGcOyetgT-Bj8WTY8tN5RTvDjq1IXQxUd0jdbdBiWX00238S6pnV3jLvxeizLQ9st8hvAee1qVDeuv8cWY2S-503BpL0FfeCJDw0hmZwmrA63ww8yQDRm3Wk5SR5PreSYsI/s16000/MPA2.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhW3_lItEiIvHRKGDqBnQeLOMNdHmw5AlT63n1F7bLBRvqLDlMzs-2Rc481PmA_9Y3m0ByKk2Th8NHoFrTkKPlXK5hEZDV7rqdoeKD9PZfQ9bPv9K9CY2eIFMz974H9ZUcIJkctUJD1ceINQiJiCfqhe_duOzPUvUT-h5y4TIYreuXh3aD1rfRYbpTd41c/w395-h400/mpa3.png)

*Super admins can review and take action on these requests in the Admin console by navigating to Security > Multi-party approval. Super admins will also receive email alerts when a 2-step verification change is requested or any other protected action is attempted.*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjrOod4LEVZxmWyssp5F9SQP34K8FcwvG7yvm2JVzOE1k1EB6BaZ2fqthyj60JxgJSFWeKPNnLTZE-rcrnssmB51cERBuqbz8bxx4t7kYvI4zi3pDngAIol5M9Z3DYuLyySJTVJ5WLcDKHOZEEyhO-HPEt6SqzbZGTfXJO-ZWgFRQFMCcktePQjffmepLY/s16000/mpa4.png)

*Admins can open a specific approval request to view more information including who is impacted by the change, what the configuration was before the change and what it will be after the change.*

### Getting started

- **Admins:** 
- This feature is available for eligible Workspace customers with two or more super admin accounts. Multi-party approvals are **OFF** by default and can be turned on in the Admin console by going to *Security > Multi-party approval settings*. Visit the Help Center to learn more about [multi-party approvals for sensitive actions](https://support.google.com/a/answer/13790448).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjHlv4iHONDCISe_dYCsTH7aXue41gAwPSkPnhDoUmyv85kHjW2VErBH6V8GCugj4cNmB0Pd9cku2-UiFOpqLk-_mHZbzOTjvRP2gtRSFmaj-kUUUBJ_zFbQYM56MzDz60CGOZCALUPfNJg2kn1k6xG_yoPfuwXob5oV57EOIlR4Ae7I35SAuk4GvSa9l0/s16000/pasted%20image%200.png)

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on April 9, 2024

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Standard, Education Plus, and Cloud Identity Premium customers
