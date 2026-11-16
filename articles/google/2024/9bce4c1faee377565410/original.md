# Data classifications labels for Gmail are now available in open beta

Source: https://workspaceupdates.googleblog.com/2024/11/open-beta-data-classification-labels-gmail.html

### What’s changing

In addition to Google Drive, we’re expanding data classification labels to now include Gmail. [Classification labels](https://support.google.com/a/answer/9292382?hl=en&ref_topic=13128179&sjid=10103587203252669323-NC) are used to classify and audit content according to organizational guidelines (“Sensitive”, “Confidential”, etc.) and apply policies, such as [data loss prevention (DLP) rules](https://support.google.com/a/answer/14767988?sjid=10103587203252669323-NC), to protect sensitive information in email messages. Classification labels will be available when using Gmail on the web – support for Gmail on mobile devices will be introduced in the coming months.

### Who’s impacted

Admins and end users

### Why it’s important

Data breaches are increasingly common and costly across all sectors, including enterprises, public sectors, and government institutions. To minimize data exfiltration and better understand the data being shared, organizations need to differentiate between various types of information and their sensitivity levels to apply data protection policies accordingly. By expanding data classification labels to Gmail, Google Workspace provides admins with a more flexible and robust system integrated with data protection capabilities to help organizations effectively categorize and protect sensitive information.

Specifically, **admins** can create:

- New classification labels or extend existing ones enabled in Drive labels for Gmail from the [Label Manager](https://workspaceupdates.googleblog.com/2024/07/label-administration-in-admin-console.html). Labels can be used to  denote department names, document types, document status, and other custom categories.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgLLDrH3qbSRNqcZl9oAwX7vJdt21X8JaoA5uH0WWG9OibN1YOQjEK-s_NgxGIiAbNuuLc-cYoEdekEIU4zsD33U7ykmb-nApQqweoD0VUR1k79wEyFf9IpXtbpl6aeHzDVIEUpydvjMzVzP0lIqoXAQNZpPo-WHubEnIDpCNybMiKe3nAIefFwi2qsyuk/s16000/6YEv5PBq6LNd7b3.png)

*The Label Manager tool can be accessed in the Admin console by going to Security > Access and data control*

- Data protection rules with classification label as a condition, to apply actions to a message based on its classification. For example, a message will be blocked if it’s classified as ‘Internal’ and is being sent to an external recipient.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgY9OXt5IKYOJ-66T5uOKvVleAC64gNFwXYGasS8Zu7JKveP4XR_yI_sJ8BJ2ztMTuEs9sltOldPHiAD8NVQH8Kd_z0hST3ZupHE7BZTRTO7qHHdZgqs-_rKTwFgCC-jK8_bAwkpzmkId52CnbyN-rgAPSO3ELNJ8WF0GlaMK5PJngMneILPwkaXzYvkVg/s16000/3iRx4zYnCggj9kf.png)

*Notification about delivery failure due to DLP policy, blocking messages labeled as ‘Confidential’ to be sent to recipients outside of the organization*

- Data protection rules to automatically apply classification labels to a message, based on its content. For example, a ‘Confidential’ label can be applied to a message if it contains sensitive financial information, such as credit card or bank account numbers.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijmlS6lZ-6VmfPewKYJqOnemsOY4LwqUAMh7MKvPsXENL7fu-4pDbi73zEJgZOnqpd8IO8UwYjcJuNlnIAeb8R8JFuerhxxeJZGebAKdrIyxnav91er-KMx8bQK1wiv8wGbePbAmZ4hRF0TKJuKgIKcJC9PlC4e2W-Q-5BbkORDG8bCmj31ixD_cdqiLY/s16000/6v7bSChJXFwcPj3%20(1).png>)

*Data protection rule with ‘Apply a label’ action. Classification label specified in the rule will be applied to a message, if message contains information matching conditions of the rule*

- DLP rules with [Confidential Mode](https://support.google.com/a/answer/7684332) as a condition to prevent sending messages with sensitive information, if it is not encrypted (Confidential Mode is not enabled)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj43ao5qezonZCqRMdrdW-RZ6GnycOEQqy48b2h_eNnYf6ZA_2JgGoSU_0E1a75kL0IzwdTv8AH9As5AiJQ9WidlLLjCrf_NESfIm3sTSWv15BwOVY30gOSMTTkRjxpAj404ipHCehvxmgrlFSprqYRs8HnIxH23Yl-eBKYmBAzr7mK9vGmIeVN-IiQPJg/s16000/99y6gq4ooB9HPYN.png)

*Data protection rule is set up to detect messages with sensitive information (credit card or passport numbers) and confidential mode disabled in order to enforce sending such info with enhanced protection measures*






- **End users** can view and apply Classification Labels when using Gmail on the web.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiYjQJkSSqqMKrU2D4eZXBI_Y4xiozQiJ8FIWh96ZrzAT1u6YNXPaj8yKn6EhlPeaVk_w4MDs1Wq5f0J16JpL2B_9_2Wx5sGtGS1d27nJbWTCOuA65KCTrcJIQPm-IeBL48abods_GihFLxp2IMf2i0OUOIjQn9OcQMKzadvaD_Se4ykAwo_Hwlw_wdtx8/s16000/8rngxVe3N8Mc4VV.png)

*Users can apply classification labels to a message, according to the organization’s data governance policies*


### Additional details

- When Data loss prevention (DLP) rules for Gmail using classification labels either as a condition or as an action, messages are scanned asynchronously. This means that the message is classified, blocked or quarantined after it leaves the sender's mailbox) and before being dispatched to the recipient. In a future release, we plan to provide synchronous support with instant notifications consistent with our synchronous support of [instant DLP enforcement for Gmail](https://workspaceupdates.googleblog.com/2024/10/gmail-data-loss-prevention-enforcement-is-now-instantaneous.html).

Note that:

- If the message is blocked as a result of the classification label applied to it, the sender will get a bounce back message.
- If the message is automatically labeled by a DLP rule, the sender will not see the label reflected in the sent message. The recipient will see the automatically applied label the same way as any other classification label applied manually by the sender.

- Only Badged options list and Multiple Options list (Single select) field types are supported in Gmail. If classification labels are enabled for usage in both Gmail and Drive, and it contains fields that are not supported in Gmail, such as date or persona, Gmail users will see the label only with fields of the supported types.

### Getting started

- **Admins:** 
- Gmail classification labels can be enabled at the domain, group level, or individual user level. You also have the option to enable existing classification labels used in Drive for use in Gmail. The Label Manager tool can be accessed by going to *Security > Access and data control* or [admin.google.com/ac/dc/labels](http://admin.google.com/ac/dc/labels) in the Admin console.
- Visit the Help Center to learn more about [getting started with classification labels](https://support.google.com/a/answer/9292382?hl=en&ref_topic=13128179&sjid=10103587203252669323-NC), [Gmail DLP & automatic classification labels](https://support.google.com/a/answer/15517856?sjid=10103587203252669323-NC), and [preventing data leaks in email and attachments](https://support.google.com/a/answer/14767988?sjid=10103587203252669323-NC).
- **Note:** Labels can be viewed by any admin in your organization with the Manage Labels privilege. They can also be visible to everyone in your organization based on the label’s permissions settings.
- **End users:** If configured by your admin, you’ll see the “Classification” option when composing a new messaging or replying to an existing message — when you open the menu, you can select labels relevant to your message. Visit the Help Center to learn more about [adding classification labels in Gmail](https://support.google.com/mail/answer/15550077).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on November 1, 2024

### Availability

- **The Label Manager and manual classification is available to Google Workspace:**
- Frontline Starter and Standard
- Business Standard and Plus
- Enterprise Standard and Plus
- Education Standard and Education Plus
- Essentials, Enterprise Essentials, and Enterprise Essentials Plus
- **Data loss prevention rules with labels as a condition or labels as an action are available to:**

- Enterprise Standard and Plus
- Education Fundamentals, Standard, Plus, and the Teaching & Learning Upgrade
- Frontline Standard
- Cloud Identity Premium (in combination with a Workspace Edition eligible for Gmail)
