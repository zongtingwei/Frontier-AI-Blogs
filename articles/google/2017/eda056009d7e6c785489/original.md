# Shielding you from Potentially Harmful Applications

Source: https://blog.google/innovation-and-ai/technology/safety-security/shielding-you-potentially-harmful-applications

# Shielding you from Potentially Harmful Applications

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/MobileSafety_Hero_A.width-200.format-webp.webp) 

Earlier this month, we [shared an overview](https://www.blog.google/topics/safety-security/geeky-detective-work-protects-you-online-automatically/) of the ways we keep you safe, on Google and on the web, more broadly. Today, we wanted to specifically focus on one element of Android security—Potentially Harmful Applications—highlighting fraudsters’ common tactics, and how we shield you from these threats.

![PHA\_SecurityIllustration.png](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/PHA_SecurityIllustration.width-1200.format-webp.webp) 

“[Potentially Harmful Applications](https://static.googleusercontent.com/media/source.android.com/en//security/reports/Google_Android_Security_PHA_classifications.pdf),” or PHAs, are Android applications that could harm you or your device, or do something unintended with the data on your device. Some examples of PHA badness include:

- **Backdoors:** Apps that let hackers control your device, giving them unauthorized access to your data.
- **Billing fraud:** Apps that charge you in an intentionally misleading way, like premium SMS scams or call scams.
- **Spyware:** Apps that collect personal information from your device without consent
- **Hostile Downloads:** Apps that download harmful programs, often through bundling with another program
- **Trojan Apps:** Apps that appear benign (e.g., a game that claims only to be a game) but actually perform undesirable actions.

![PHA\_illustration.png](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/PHA_illustration.width-100.format-webp.webp) 

As we [described](https://www.blog.google/topics/safety-security/geeky-detective-work-protects-you-online-automatically/) in the Safer Internet post, we have a variety of automated systems that help keep you safe on Android, starting with Verify Apps—one of our key defenses against PHAs.

Verify Apps is a cloud-based service that proactively checks every application prior to install to determine if the application is potentially harmful, and subsequently rechecks devices regularly to help ensure they’re safe. [Verify Apps checks more than 6 billion installed applications](https://security.googleblog.com/2016/04/android-security-2015-annual-report.html) and scans around 400 million devices per day. If Verify Apps detects a PHA before you install it or on your device if, it will prompt you to remove the app immediately.

![Testapp.png](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Testapp_U8K5gCO.width-1200.format-webp.webp) 

Sometimes, Verify Apps will remove an application without requiring you to confirm the removal. This is an action we’ll take very rarely, but if a PHA is purely harmful, has no possible benefit to users, or is  impossible for you to remove on your own, we’ll zap it automatically. Ongoing protection from Verify Apps has ensured that in 2015, over 99 percent of all Android devices were [free of known PHAs](https://static.googleusercontent.com/media/source.android.com/en//security/reports/Google_Android_Security_2015_Report_Final.pdf).

Verify Apps is just one of many protections we’ve instituted on Android to keep billions of people and devices safe. Just as PHAs are constantly evolving their tactics, we’re constantly improving our protections. We’ll continue to take action when we have the slightest suspicion that something might not be right. And we’re committed to educating and protecting people from current and future security threats—on mobile and online in general.

Be sure to check if [Verify Apps is enabled](https://support.google.com/accounts/answer/2812853) on your Android device, and stay clear from harmful apps by only installing from a trusted source.
