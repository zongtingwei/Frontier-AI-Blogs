# Gemini-powered data classification in Google Drive is now generally available 

Source: https://workspaceupdates.googleblog.com/2026/11/gemini-powered-data-classification-in-Google-Drive-is-now-generally-available.html

[Gemini-powered AI classification](https://knowledge.workspace.google.com/admin/security/label-google-drive-files-automatically-using-ai-classification) in Google Drive is now generally available. Following our [open beta](https://workspaceupdates.googleblog.com/2026/08/gemini-based-data-classification-in-Google-Drive-is-now-available-in-open-beta.html), administrators can now deploy natural-language classification instructions at scale with two new capabilities designed to provide admins a better understanding of automated data classification for their files:

- **Test your instructions:** Before deploying the new instructions, admins can test and refine Gemini instructions directly in the Admin console to preview which label Gemini will apply to files.
- **Real-time reporting:** Admins can monitor near real-time metrics on the files that AI classification has labeled. On the [model details](https://knowledge.workspace.google.com/admin/security/label-google-drive-files-automatically-using-ai-classification#monitor) page, admins can view the number of labeled files, user acceptance for labels, and Drive inventory reporting.

By automating file identification and labeling across Drive, AI classification helps organizations enforce granular data loss prevention (DLP) policies at scale, establish retention rules, and utilize label metadata during audit investigations. This also becomes a critical aspect in elevating an organization’s security posture in the agentic era, preventing agentic workflows from accessing and acting autonomously on sensitive data.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEheSqVo0P1mJ3f1AUsWu_foTuxmg-H7PlV5GNPK9U-21ZLoY92Vso8cP9o3Qs-wCx45SNSSTyv7oQjV6HkhfNoRAWTs_69zwUrYS5NxI34SrvKdyuqAQ2Ks40wNgDWcIKNTrtCTiq8pV7Yb4c61ZOtE7PYdgusGSKLWz92WPLTi2HuCjkz277A-lSW-CrE/s1600/Gemini-powered%20data%20classification%20in%20Google%20Drive%20is%20now%20generally%20available%20%20-%206224%20-%201.gif) | 
| *Test instructions before deployment* | 

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgIZoy_IX5acWtsWzXslF9tbxMQP929V3nkNpU2slZB9JgZ9Ejf_Xw19-J22E841uzGVQ0s0RayR-2nWHnEU_KHxDKc8xKKf155bf1YGw5iKpviwmueXZWt3SdhPa1xRnWY0-q2eMDTxfUQa32POBeWeML8zPi8gJ5u-om06A7Rig94lSxJ5oMpHwaQ_E8/s1600/Gemini-powered%20data%20classification%20in%20Google%20Drive%20is%20now%20generally%20available%20%20-%206224%20-%202.jpeg) | 
| *Real-time reporting on files AI classification has labeled* | 

**Additional details**

This feature leverages Gemini models to apply data classification labels to files in Google Drive. Previously, AI classification required admins to identify and manually label training files for the AI model to learn the types of data associated with each data classification level. With this new capability, Gemini models offer admins an alternative method for data classification that is faster and more efficient, eliminating the need for manual model training and replacing it with administrator-defined instructions.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhHM4cgvjM_XQU5v5bwgndUzNqc04mR9ZPaDa9OKx35iEIisOsgI_viFxYrcfT7T6_BATNteZ3WsEvklIfjaCohEdBlQ0dyON3Xnci3M8Td2PgzISh3sqGlVDDPb3MzEJ_i-K6204a3rw96MaewQttBp44wPkW5T1uRPpUAKVZxk4iguZ8QPbm7y5yYQYA/s1600/Gemini-powered%20data%20classification%20in%20Google%20Drive%20is%20now%20generally%20available%20%20-%206224%20-%203.gif) | 
| *In the Admin console, Gemini models interpret instructions, evaluate files, and apply appropriate data classification labels.* | 

Administrators maintain full control of the Gemini-based data classification process. They select the label, provide Gemini with instructions, and scope the audience for the files being evaluated. For Gemini-labeled files, editors and owners of those files with the appropriate label permissions will have the opportunity to either review and accept, or modify the automatically-applied label. Audit logs capture when files are labeled, including any user acceptance or modification of a Gemini-applied label.

**Key capabilities and limits**

- **Model limits:** Organizations are limited to 1 active Gemini instruction model, however, they can create up to 5 AI classification models in total (combining custom-trained ML models and Gemini instruction models).
- **Eligible files and content:** Files must be stored in Shared Drives or owned by users with supported licenses. Typically the Gemini model needs at least 50 words and 200 characters of readable or OCR-extracted text to yield a high quality verdict. Client-side encrypted files and non-text media without readable text are skipped.
- **Label eligibility and priority:** Labels must use a published single-select options list or badge list field. Gemini classification will not overwrite labels manually applied, accepted, or modified by users, nor labels applied by data loss prevention (DLP) rules.
- **Automatic backfill:** Enabling auto-apply initiates a one-time scan of existing and inactive files (typically starting within 1 to 2 weeks, though completion may take weeks or months depending on size and volume of files that need to be backfilled. When instructions are updated, they apply to future uploads and new content. On-demand rescanning of previously evaluated files is not included in this release.
- **Data regions & privacy:** Gemini-based AI classification respects your [Google Workspace Data Regions](https://knowledge.workspace.google.com/admin/compliance/data-covered-by-data-regions) settings. Eligible Drive content is processed and stored within your designated region (US or Europe) based on the file owner or Shared Drive policy. Your Drive files and prompts remain isolated to your organization and are never used to train Google's global models.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Extended rollout (more than 15 days for feature visibility) starting on November 17, 2026. We expect the rollout to complete by December 15, 2026

### Getting started

- **Admins:** For customers on a supported product license, the option for configuring Gemini-based AI classification instructions will appear in the Workspace Admin Console under the Data Classification option in the Security section (Security > Access and data control > Data classification). Use our Help Center to [learn more](https://knowledge.workspace.google.com/admin/security/label-google-drive-files-automatically-using-ai-classification).
- **End users:** There is no end user setting for this feature.

### Availability

- **Enterprise:** Enterprise Plus
- **Education:** Google AI Pro for Education
- **Other Editions:** Frontline Plus

### Resources

- Google Workspace Admin Help | Security & data protection: [Label Google Drive files automatically using AI classification](https://knowledge.workspace.google.com/admin/security/label-google-drive-files-automatically-using-ai-classification)
