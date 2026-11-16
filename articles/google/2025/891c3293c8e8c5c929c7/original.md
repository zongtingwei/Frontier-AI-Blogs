# Gmail data classification update: include header or footer message

Source: https://workspaceupdates.googleblog.com/2025/12/gmail-data-classification-header-footer-messages.html

### What’s changing

Earlier this year, data classification labels for Gmail became generally available. Admins can use this feature to classify and audit email content according to organizational guidelines (“Sensitive,” “Confidential,” etc.) and apply policies, such as [data loss prevention (DLP) rules](https://support.google.com/a/answer/14767988?sjid=10103587203252669323-NC), to protect sensitive information in email messages.

We have expanded this functionality to include the ability to create a DLP rule that adds a header or footer message to email messages. Critically, header and footer messages will be shown to users outside of your domain, which helps ensure external users are aware of the sensitivity of the message and any handling requirements. DLP rules are applied to outbound messages from your domain based on how you have configured the rule scope and conditions. As a reminder, the actual classification label is only visible to recipients in your domain.

Admins can customize the information shown in the header or footer message, including links to further information on handling information. Headers and footers are visible on all device types, both within and outside of your domain.

| ![Selecting “Add footer message” when creating a rule](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWNZRAcqp8AMoCs2p7qIQaLPj5XgKjJGEyntSZ9kUt6T5S5du7lKzYOSVK6JSFsCJfqLKQ67bj-G8pe46_QWbpqR2LqmJ6RZvRWbfg1LkS-7OZBb5z2MGj0rQdorpKjjf0P2YJmRT8AKpalWImtJ2vRPfOX5buX0b3sT4bJLji4m7HZaQsFvBCpBUXX1DQ/s16000/Selecting%20%E2%80%9CAdd%20footer%20message%E2%80%9D%20when%20creating%20a%20rule%20.png) | 
| *Selecting “Add footer message” when creating a rule*  | 

| ![Once the email is sent, the banner will appear in the body of the email.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjt519drktej-xKtrW5bGzGHHgYCg2Xhzw-inM1DQoB3zZCuc-apsQ2yIC2sJDR8g-4psXIYXg_SNvHnb5eVDER1EXyeJKfo2XR4-Q4813ty_Ui3ZNZJpn8DagSMS5jhUiRM9Tv-hSqCriYaBpoOKC26Wi7B7Wms0K9424zw2kWc84xNzds4CYpeeGgsZ5j/s16000/Once%20the%20email%20is%20sent,%20the%20banner%20will%20appear%20in%20the%20body%20of%20the%20email.%20.png) | 
| *Once the email is sent, the banner will appear in the body of the email*  | 

For more information on data classification labels for Gmail, [please refer to our previous announcement](https://workspaceupdates.googleblog.com/2025/04/data-classification-labels-for-gmail-generally-available.html).

### Getting started

- **Admins:** Visit the Help Center to learn more about [getting started with classification labels](https://support.google.com/a/answer/9292382?hl=en&ref_topic=13128179&sjid=10103587203252669323-NC), [Gmail DLP & automatic classification labels](https://support.google.com/a/answer/15517856?sjid=10103587203252669323-NC), and [preventing data leaks in email and attachments](https://support.google.com/a/answer/14767988?sjid=10103587203252669323-NC).
- **End users:** No action is required. Footers will automatically be applied to your messages depending on your admin configuration.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now

### Availability

Data loss prevention rules with labels as a condition or labels as an action are available to:

- Enterprise Standard and Plus
- Education Fundamentals, Standard, Plus, and the Teaching & Learning Upgrade
- Frontline Standard and Plus
- Cloud Identity Premium (with Workspace plan that includes Gmail)
