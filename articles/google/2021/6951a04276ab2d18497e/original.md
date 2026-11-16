# Specify which attributes are available for the Secure LDAP client

Source: https://workspaceupdates.googleblog.com/2021/05/specify-available-attributes-for-secure-ldap-client.html

### What’s changing

The [Secure LDAP service](https://support.google.com/cloudidentity/answer/9048516) provides a simple and secure way to connect your LDAP-based applications and services to Cloud Identity or Google Workspace. Admins can now specify which attributes they’d like to make available for the LDAP Client:

- **System attributes:** Default user attributes that are available for all user accounts—for example, Email, Phone, and Address. Note that you can't disable this option.
- **Public custom attributes:** Custom user attributes that are marked as visible to the organization.
- **Private custom attributes:** Custom user attributes that are marked as visible only to the user and administrators. Use caution when using private custom attributes, as you're exposing private information to the LDAP client.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDh6Laju770r8XLxZt0XZ_t0WUPHJA8K9IxSkhzcfr-RrcSmGdly7Ywn1LK8CZeeISZHXbBL9Q5UuNcWnLt9OFxU-e0D1utfGPPuOlacGsA5_TdCogEPQ4Auiw9W6mT4JF3dC-GzGzgj4/w640-h584/pasted+image+0.png)

### Who’s impacted

Admins and end users

### Why it’s important

LDAP clients are in the secure LDAP service, which enables users to access traditional LDAP-based apps and IT infrastructure using their Google Workspace credentials. This new feature gives admins more control over the connections your LDAP-based applications and services use to interact with Google Workspace and Cloud Identity services. 


### Additional details

**Custom attribute naming requirements and guidelines:**

- Names for custom attributes can contain only alphanumeric text and hyphens.
- There should be no duplicate attribute names across all custom schemas.
- If the custom attribute name matches with an existing system attribute, we will return the system attribute value.

**Important:**If attribute names don't adhere to the above guidelines, the attribute values in question are excluded from the LDAP response.

### Getting started

- **Admins:** Visit the Help Center to learn more about the [Secure LDAP service](https://support.google.com/cloudidentity/answer/9048516), [creating custom attributes for user profiles](https://support.google.com/a/answer/6208725), and [configuring access permissions](https://support.google.com/a/answer/9058751).
- **End users:** No action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) May 5, 2021

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Fundamentals, and Education Plus, G Suite Enterprise, and Cloud Identity Premium customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Frontline, and Nonprofits, as well as G Suite Basic and Business customers
