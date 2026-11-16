# 8 swift steps G Suite admins can take to secure business data

Source: https://workspaceupdates.googleblog.com/2017/10/8-swift-steps-g-suite-admins-can-take.html

*(Cross-posted from[The Keyword](https://www.blog.google/products/g-suite/8-swift-steps-g-suite-admins-can-take-secure-business-data/))*

Security doesn’t have to be complicated. With G Suite, admins can manage and help protect their users with minimal effort because we've designed our tools to be intuitive—like Vault, which helps with eDiscovery and audit needs, and data loss prevention, which helps ensure that your “‘aha”’ moments stay yours. Here are some key security controls that you can deploy with just a few clicks to get more fine-grained control of your organization's security.

**1. Enable Hangouts out-of-domain warnings**

If your business allows employees to chat with external users on Hangouts, turn on a setting that will show warnings to your users if anyone outside of your domain tries to join a Hangout, and split existing group chats so external users can’t see previous internal conversations. This substantially reduces the risk of data leaks or falling prey to social engineering attacks.

*(Admin console > Apps > G Suite > Google Hangouts > Chat settings > Sharing options)*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhsiZ1_WQvSIaLf6ufFFAmpWEL5U91xbDcISYFoE09VX2B9tdEFvZOSJqRHxEKyZ6sSjP3uV5WRX3nThae9HdYJ7ZK8EbCa33GsjFIA7ibmnPHh2Y26ZJm74BFdxi1njaX_gxz1w_u5n6M/s640/Hangouts+warning.png)

**2. Disable email forwarding**

Exercising

[this option](https://support.google.com/a/answer/2491924)will disable the automatic email forwarding feature for users, which in turn helps reduce the risk of data exfiltration in the event a user’s credentials are compromised.

*(Admin console > Apps > G Suite > Gmail > Advanced settings)*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjGhHGQzYiNhVBZBFVv8QmUbNCvCoF0Ks9YxJBW8NlqrNdapIFWlTjjip0NsUxnRNKvDc_fd6V0SaS7PXwMhMspA4bvnaty4gBv3o-EcglzQhkFosJ64oOY3TnmmbEPbeR2Ltmoo1qWWDQ/s640/Forwarding.png)

**3. Enable early phishing detection**

Enabling this option adds further checks on potentially suspicious emails prior to delivery.

[Early phishing detection](https://support.google.com/a/answer/7380368)utilizes a dedicated machine learning model that selectively delays messages to perform rigorous phishing analysis. Less than 0.05 percent of messages on average get delayed by a few minutes, so your users will still get their information fast.

*(Admin console > Apps > G Suite > Gmail > Advanced settings)*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgVjc6afmWSk8IN2OB3gE1enkG7NZv1aPucKVxgZCbYEaKEbDUvAJWmLeW31fHifnAyMvNpPK9wdkWTQiY6rKsPIhQMBNrC_zN28Bx5sDn5NqRbUAPw9tylXnzoSbU8bEVcMRROcYMyKjU/s640/Message+scanning.png)

**4. Examine OAuth-based access to third-party apps**

[OAuth apps whitelisting](https://support.google.com/a/answer/7281227)helps keep company data safe by letting you specifically select which third-party apps are allowed to access users’ G Suite data. Once an app is part of a whitelist, users can choose to grant authorized access to their G Suite apps data. This helps to prevent malicious apps from tricking people into accidentally granting access to corporate data.

*(Admin console > Security > G Suite API Permissions)*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhOyNMT9CCVZ7bkEp5Lg-ceuIpvWuD_6x5k46LdB-VbuOj7C6flbz9A4djyzYtbeqE36dGlrfMeq4QkkguB1-qdkwzv9ArZrBEKM84P20W0p87e1Xdt53WyBJy7ENAXtP4gUDnBKHSh-sQ/s640/API+permissions.png)

**5. Check that unintended external reply warning for Gmail is turned on**

Gmail can display

[unintended external reply warnings](https://support.google.com/a/answer/7380041)to users to help prevent data loss. You can enable this option to ensure that if your users try to respond to someone outside of your company domain, they’ll receive a quick warning to make sure they intended to send that email. Because Gmail has contextual intelligence, it knows if the recipient is an existing contact or someone your users interact with regularly, so it only displays relevant warnings. This option is on by default.

*(Admin console > Apps > G Suite > Gmail > Advanced settings)*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiScTXXuYST7p3KA-AG-As1ZJ3ID1xBZCAK5rkBl76clUzYXwlonitGkx6Ivfa6GpGZTCR11r5UzF7OWm9DRa_LNLZ8u1DEfKttrSCvdJOZubBrwgZFKW1hWLBsrQTLM3NOKsFcu_YJ2co/s640/External+reply+warning.png)

**6. Restrict external calendar**

To reduce the incidence of data leaks, make sure that Google Calendar details

[aren’t shared outside your domain](https://support.google.com/a/answer/60765). Limiting sharing to “free” or “busy” information protects you from social engineering attacks that depend on gleaning information from meeting titles and attendees.

*(Admin console > Apps > G Suite > Calendar > Sharing settings)*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj_nVmdB0HPuU8RgVcD3Grlh0rCcZxO1FDXXRCf84vBA5DnVRdLLpxuRQHqLddV_6G4t6rahN5A6HL2H0pt7RQCjqGXayxaaMRs6nV_Cip2hOf-_MknfKmk5U6nEDeVqEBlOTAI7sD0jV0/s640/Calendar+sharing.png)

**7. Limit access to Google Groups**

By setting

[default Google group access to private](https://support.google.com/a/answer/167097), you can limit external access to information channels that may contain confidential business information, like upcoming projects.

*(Admin console > Apps > G Suite > Groups for Business > Sharing settings)*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhx_oa0qEeC42v11gCcNb0WuMyIKrvMJ7APZ0mTUJwCVRl-aBNByGcN9TrqaeGlR0sFe5wKhXXVATaNnTzfvQ5ZbhcYynUkgZBA3fpD6ebYGAK9tjnZwf8zOR9F1fxAcitcOqY0dOZBkM0/s640/Groups+access.png)

**8. Set Google+ access restrictions**

Make the default

[sharing setting](https://support.google.com/a/answer/2677328)for Google+ restricted and

[disable discoverability](https://support.google.com/a/answer/4524919)of Google+ profiles outside your domain. Both of these actions can help you control access to critical business information.

*(Admin console > Apps > G Suite > Google+ > Advanced settings)*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhxcfxzJiJgcHrQ4zryD63ndHeqLXRcbJaHNEOBYReLWu9lJNfyOmz1BwGV3a3kGculjWH3jAcsk8kr1JZ4tkfEpSnACgyptErCOZRidpO0gZnMQosA8FriLI9-NfPXjxs9z0EUD0ravuU/s640/Sharing+posts.png)


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiBIbEjyUJL-BURLoV0FOUSHmKyT1fkPFoltesHKFOhHM_4tz1xRLXcpVyZOslS3rhJBAc4Xktma82Makg9GHPx4PlkyL2_ka3e9I3whCf842HeYxy0_sMzmiDp-BOEK0heWq8nEnc7cIk/s640/Profile+discoverability.png)

Every company has their own unique set of business requirements that need to work in rhythm with their security requirements. By evaluating and implementing some of these suggested security controls, you can make a marked difference in your company’s security posture—with just a few clicks. See

[this post](https://gsuiteupdates.googleblog.com/2017/09/7-ways-admins-can-help-secure-accounts.html)for other security tips.

[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
