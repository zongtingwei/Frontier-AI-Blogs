# Train multiple models for AI classification for Google Drive on demand 

Source: https://workspaceupdates.googleblog.com/2025/07/google-drive-ai-classification-updates-multi-model-support-on-demand-model-training.html

### What’s changing

We’re introducing several changes to make the act of training custom AI models for data classification in Google Drive more efficient:

- **Multi-model Support:** When AI classification first launched, the product supported training a single model for a single label field.  Now, customers can train up to five unique models.  Common use cases for multiple models are:
- Models for different labels
- Models for different fields of a single label
- Multiple models for the same label & field combination, with different training datasets curated for separate audiences

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj7PGXk88ekHNDgD_k3HppzcVcrzL006I3LPHCcCp0Ip3ewDtWg7ilgEegnFZagUfpq5ML9CQXKq5O49BfzjzVWd1NYZrr8S5hM8xagq8_Sr_KWKcd3X9hBjKY2o4rPFUXoLaR603CNg8e4or-KIuBAQFP7SeJLNCWwd-tMl-hpQBExiRE0kxYXfODNQCs/s16000/unnamed%20(10).png>)

- **On-demand Training:** Training AI classification models can be an interactive process.  With the former version of the product, the models would train on a predefined schedule.  Now, the administrator can decide when to train the model, initiating the training process on demand – enabling organizations to move at their own pace!

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjUK-WGkKs0UIayEc1idO3kE2HKMt-ehVKA4FYudH83NQbXE-2hj_RjlwZ9aDRCn2-kzX0HAv09RqL5ptFuOknCjm6CkqXNEfdncSdwNkLChW3YOnN_4B8l20XkUuykiD0IU0Rk32g366fxygcg3wjKDqN9ZcEuId87Waxln1TaSWAyL6wkFASF2TU-XkA/s16000/unnamed%20(11).png>)

- **Refreshed UI:** We’ve redesigned the AI classification experience from the ground up with a new onboarding flow and model details page.  With the redesigned UI, Workspace Administrators will now see richer insights into the status of model training, metrics on their training data, model recall scores, and a history of their model versions.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi8zGmz8VoETlb2rP_6RzBll2CV4ey9LyJ885wRqqq5j_ypx4NWCidxpxCMmoHwP6WstUdU7Uuub0DB5064FzNhEdTtWHZsDZFYPf8Cdy7rD1AeGxK82pyRw5aCySfDhSU8Fx3vJKi4V16TMQy56N5KhuD18WT9Zzy-YfMw0nP68GT7XASLLXWQfj0af-k/s16000/unnamed%20(12).png>)

### Who’s impacted

### - Admins


### Why it matters

### - Powered by privacy-preserving AI models that can be uniquely trained on specific customer needs, AI classification automatically identifies, classifies, and labels files in Google Drive. This helps organizations standardize data classification and achieve labeling consistency at scale. Labels can then be used to trigger rules on files that can and cannot be shared through [data loss prevention (DLP) controls, lifecycle management policies](https://support.google.com/a/answer/9843931?hl=en), as well as [audit and reporting use cases](https://workspaceupdates.googleblog.com/2024/07/drive-inventory-reporting-beta.html). These latest enhancements give admins the flexibility to train models when they need to and for the specific and dynamic needs of their organization.


### Getting started

- **Admins:** To access the Label Manager in the Admin console, go to [https://admin.google.com/ac/dc/](https://admin.google.com/ac/dc/) or Security > Access and data control > Data classification). Visit the Help Center to learn more about [labeling Google Drive files automatically using AI classification](https://support.google.com/a?p=ai_classification_labels).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on July 30th

### Availability

Available for Google Workspace:

- Enterprise Plus
- Frontline Plus
- Gemini Education Premium add-on

Anyone who previously purchased these add-ons will also receive this feature:

- Gemini Enterprise\*
- AI Security\*

\*As of January 15, 2025, we’re no longer offering the Gemini Business and Gemini Enterprise add-ons for sale. Please refer to [this announcement for more details](https://workspaceupdates.googleblog.com/2025/01/expanding-google-ai-to-more-of-google-workspace.html).
