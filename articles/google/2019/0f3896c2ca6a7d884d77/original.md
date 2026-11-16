# SSO + network mask domains can now force Google password reset on next login

Source: https://workspaceupdates.googleblog.com/2019/05/force-password-reset-3rd-party-identity.html

### What’s changing

We’re providing more control over user password policies for some customers using
[third-party identity providers (IdPs) via SAML](https://support.google.com/a/answer/60224). Previously, these customers could not enforce the “Require password change” setting for their users. Now, SSO customers who have a

[network mask](https://support.google.com/a/answer/6369487)defined can turn on this setting and force their users to change their Google password the next time they log in using their G Suite or Cloud Identity credentials.

### Who’s impacted

Admins only
### Why you’d use it

For many customers who use third-party IdPs via SAML, preventing “Require password change” is the desired behavior. Their users only need to know their credentials for their IdP so forcing them to change their Google password is not meaningful.
However, some G Suite admins in domains with a third-party IdP use a network mask to allow some of their users to log in using their G Suite or Cloud Identity credentials. In such deployments, there may be users who sign in using their G Suite credentials. For these users, admins may want to generate a temporary password and then have the user change it on the next login. This update will help admins of domains that use SSO and a network mask to do this.

### How to get started

- **Admins:** This update will only impact domains with a SAML IdP configured for SSO and a network mask. To check if you have a network mask, go to *Admin console > Security > Network masks* and see if there’s information defined.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjPBMiBEhwrqsgDglnTQutgxSUCzFvAuzS-pU3zLl5o_SP-Ku_5g50vC6Tu3dyzUSwgJTeX4divznJsYUnbkVK_5PZXWn0_mruG1HduXrMKm8p1kFyIMcmpEpq2rZVpdaX-5CJdtNmBRPw/s640/SSO+netmask+1.png)

- Admins at domains with SAML IdP configured for SSO and a network mask can turn on the setting in the Admin console (“Require password change”) or via the Admin SDK (“[Do Force password change on Next Login](https://developers.google.com/admin-sdk/directory/v1/reference/users/update)”). Once turned on, it will be enforced for that user’s next login. See the sample screenshot below.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWOOStQvgbSSlJ5nu6Xw1AxlT_FGc8hupLRZ7s2aHv9_xqZP9ZIQR3B8z9pUJOJ1BRvipmjMJVyI15IBY9lLRHnxLFavKK2bNe5KmkJL_O7Cjuvu4Q7i4Uj06KwNZmIBEgSHAE9AtR81c/s640/SSO+Netmask+2.png)

- If your domain has SSO but does not have a network mask configured, then there will be no change. The required password change option will show as OFF and you won’t be able to turn it on. See the sample screenshot below.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhafWeMPODRYhnZa4VbeLKWMnEVpPydpUaat_FlfzT7hAn1vQRPk8bWJg4F3I2fcxJKflr06ThM9WqUJcGvDmN_mNYbJzJzfnb-zVkpmWe8QjlisJueCbhtY6hU9jYdsF6pbgS8SdyGZAA/s640/sso+netmask+3.png)

### Helpful links

[Help Center: Set up single sign-on for managed Google Accounts using third-party Identity providers](https://support.google.com/a/answer/60224)

[G Suite Admin SDK documentation for updating user details](https://developers.google.com/admin-sdk/directory/v1/reference/users/update)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Available immediately
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Available immediately

**G Suite editions**

- Available to all G Suite editions

**On/off by default?**

- The new setting is automatically available depending on whether or not an SSO domain has a network mask configured.

**Stay up to date with G Suite launches**
