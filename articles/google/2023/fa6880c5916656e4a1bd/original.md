# Edit your client-side encrypted Excel files with Google Sheets

Source: https://workspaceupdates.googleblog.com/2023/08/edit-client-side-encrypted-excel-files-with-google-sheets.html

This announcement was made at [Google Cloud Next ‘23](https://cloud.withgoogle.com/next). Visit the Workspace Blog to learn more about [latest security updates](https://workspace.google.com/blog/identity-and-security/accelerating-zero-trust-and-digital-sovereignty-ai) and the [next wave of AI innovation in Workspace](https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available).

### What’s changing

Launching in beta, you can now view and edit client-side encrypted Excel files with Google Sheets. Any changes made are saved in the original Excel format. We are making it easy for you to leverage Google Workspace with the tools and formats you already use while preserving confidentiality of your sensitive data with client-side encryption.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhci2Uno-s0xoGZDZJYAC29qRNeg0Q7QRCzDJUqjynrGa2IdKW0SfHRTxW6Z63w2tK9my5zKZHQ-PYpQLC4vAKLC7SzL6kEOcb8_SRRWZr73H0sHLQ_dm_96En1W7BzspPPdg7ygSKS8cP1d5XloyBz57fM8wJcwTLiGtmJL7LvkpVUAP9MnhERqN6CW_4/s16000/crgf.png)

*In Google Sheets, navigate to File > Import.*

### Additional details

With this release:

- You can only view and edit .xslx Excel file types. Additional Excel and tabular file types are not supported.
- The maximum supported file size is 20MB.
- Maximum number of cells that can be opened is 5 million.

As we continue to improve Office editing in encrypted Google Sheets, you may encounter incompatibilities for certain features.

Some features are not displayed and/or editable, but will be preserved in the document and viewable in Microsoft Office.

Other features may be lost or altered in the latest version of the file when it is edited in Google Sheets. You will see a notification within the document if editing will cause any features to be lost or altered.

### Getting started

- **Admins:** Client-side encryption can be enabled at the domain, OU, and Group levels (***Admin console > Security > Access and data control > Client-side encryption***). Visit our Help Center to learn more about [client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486).
- **End users:** If client-side encryption is enabled by your admin, use our Help Center to learn more about [working with encrypted files in Drive, Docs, Sheets & Slides](https://support.google.com/docs?p=add_encryption).

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility)starting on August 31, 2023
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on September 14, 2023

### Availability

- Available to Google Workspace Enterprise Plus, Education Standard and Education Plus customers

### Resources

- [Google Workspace Admin Help: About client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486)
- [Google Help: Get started with encrypted files in Drive, Docs, Sheets & Slides](https://support.google.com/docs/answer/10519333?p=editors_encryption)
- [Work with Office files using Office editing](https://support.google.com/drive/answer/9276408)
- [Google Workspace Updates Blog: Stronger data security and privacy with Google Workspace Client-side encryption, GA support for Drive, Docs, Sheets, and Slides](https://workspaceupdates.googleblog.com/2022/03/stronger-data-security-and-privacy-with.html)
