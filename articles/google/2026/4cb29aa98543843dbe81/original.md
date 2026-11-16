# Gemini-based data classification in Google Drive is now available in open beta

Source: https://workspaceupdates.googleblog.com/2026/08/gemini-based-data-classification-in-Google-Drive-is-now-available-in-open-beta.html

[Gemini-powered AI classification](https://knowledge.workspace.google.com/admin/security/label-google-drive-files-automatically-using-ai-classification) in Google Drive is now available in open beta.

By automating file identification and labeling across Drive, AI classification helps organizations enforce granular data loss prevention (DLP) policies at scale, establish retention rules, and utilize label metadata during audit investigations. This also becomes a critical aspect in elevating an organization’s security posture in the agentic era, preventing agentic workflows from accessing and acting autonomously on sensitive data.

This feature leverages Gemini models to apply data classification labels to files in Google Drive. Previously, AI classification required admins to identify and manually label training files for the AI model to learn the types of data associated with each data classification level. With this new capability, Gemini models offer admins an alternative method for data classification that is faster and more efficient, eliminating the need for manual model training and replacing it with administrator-defined instructions.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEidGoZqay3RHxHpgIRLDLW_0tpY1V_S2VsWnI7w-h9PMV2LufCxhCLzYkq7KMKEYKF0pddF66HBomxAtoo-YXaCqGg3ZpdXw0pCNI0d0NhZmBTu8toEToWLBWkWSlRF0COr9Iprp0d9d1J2IQD_KD-DDCCu5d-dZYaMvbvmCEPyuMqGPm932qtCbXsYrtA/s1600/Gemini-based%20data%20classification%20in%20Google%20Drive%20is%20now%20available%20in%20open%20beta%20%20-%206224%20-%201.gif) | 
| *In the Admin console, Gemini models interpret instructions, evaluate files, and apply appropriate data classification labels.* | 

Administrators maintain full control of the Gemini-based data classification process. They select the label, provide Gemini with instructions, and scope the audience for the files being evaluated. For Gemini-labeled files, editors and owners of those files with the appropriate label permissions will have the opportunity to either review and accept, or modify the automatically-applied label. Audit logs capture when files are labeled, including any user acceptance or modification of a Gemini-applied label.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj0dK1ZUpR5FoP839s3idpQFoHObprIZ8PqrhOWWKzoHJ6FPffbvYQIjGd8NIdb6KNXFHm0bJtt9Oyx0QH5RXsgpCQLK98O5MxZk_lGaW9Pr1d7X-pLtb4flmEHorD5_Rc0OzJBknBB-mc6VYvXVwdwu9oaznoy4T7xSe51Azc4geMlyubqiJXxR6KJPsA/s1600/Gemini-based%20data%20classification%20in%20Google%20Drive%20is%20now%20available%20in%20open%20beta%20%20-%206224%20-%202.gif) | 
| *In the Admin console, once enabled, Workspace Admins can see metrics on the labels applied to files by Gemini.* | 

Data classification is a critical activity for organizations that are conscious about data protection, compliance, and reporting. However, data classification can also be challenging to put into practice, particularly when it comes to accurately classifying files at scale. By using the new Gemini-based capabilities in AI classification for Drive, admins are able to achieve a higher degree of data classification accuracy at scale.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout to Open Beta — targeting completion by September 30th.

### Getting started

- **Admins:** For customers on a supported product license, the option for configuring Gemini-based AI classification instructions will appear in the Workspace Admin Console under the Data Classification option in the Security section (Security > Access and data control > Data classification). Use our Help Center to [learn more](https://knowledge.workspace.google.com/admin/security/label-google-drive-files-automatically-using-ai-classification).
- **End users:** There is no end user setting for this feature.

### Availability

- **Enterprise:** Enterprise Plus
- **Education:** Google AI Pro for Education
- **Other Editions:** Frontline Plus
