# Say “yes” to HTTPS: Chrome secures the web, one site at a time

Source: https://blog.google/innovation-and-ai/technology/safety-security/say-yes-https-chrome-secures-web-one-site-time

# Say “yes” to HTTPS: Chrome secures the web, one site at a time

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/chromesecurity_apr12.2e16d0ba.fil.width-200.format-webp.webp) 

*Editor’s note: October is Cybersecurity Awareness Month, and we're celebrating with a series of security announcements this week. See our earlier posts on [new security protections tailored for you](https://www.blog.google/topics/safety-security/new-security-protections-tailored-you/), our new [Advanced Protection Program](https://www.blog.google/topics/safety-security/googles-strongest-security-those-who-need-it-most/), and our [progress fighting phishing](https://www.blog.google/topics/safety-security/fighting-phishing-smarter-protections/).*

Security has always been one of Chrome’s core principles—we constantly work to build the most secure web browser to protect our users. [Two recent studies](https://www.blog.google/topics/connected-workspaces/2-new-white-papers-examine-enterprise-web-browser-security/) concluded that Chrome was the most secure web browser in multiple aspects of security, with high rates of catching dangerous and deceptive sites, lightning-fast patching of vulnerabilities, and multiple layers of defenses.

About a year ago, we [announced](https://security.googleblog.com/2016/09/moving-towards-more-secure-web.html) that we would begin marking all sites that are not encrypted with HTTPS as “not secure” in Chrome. We wanted to help people understand when the site they're on is not secure, and at the same time, provide motivation to that site's owner to improve the security of their site. We knew this would take some time, and so we started by only marking pages without encryption that collect passwords and credit cards. In the next phase, we [began](https://blog.chromium.org/2017/04/next-steps-toward-more-connection.html) showing the “not secure” warning in two additional situations: when people enter data on an HTTP page, and on all HTTP pages visited in Incognito mode.

![http search](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/http-search.gif) 

It’s only been a year, but HTTPS usage has already made some incredible progress. You can see all of this in our public [Transparency Report](https://transparencyreport.google.com/https/overview?hl=en):

- 64 percent of Chrome traffic on Android is now protected, up from 42 percent a year ago.
- Over 75 percent of Chrome traffic on both ChromeOS and Mac is now protected, up from 60 percent on Mac and 67 percent on Chrome OS a year ago
- 71 of the top 100 sites on the web use HTTPS by default, up from 37 a year ago

![percentage of page loads over HTTPS in Chrome by platform](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/chart.width-1200.format-webp.webp) 

We’re also excited to see HTTPS usage increasing around the world. For example, we’ve seen HTTPS usage surge recently in Japan; large sites like [Rakuten](https://techblog.rakuten.co.jp/2017/08/23/rakutensjourneytohttps/), [Cookpad](http://techlife.cookpad.com/entry/2017/04/19/190901), [Ameblo](https://developers.cyberagent.co.jp/blog/archives/7743/), and [Yahoo Japan](https://about.yahoo.co.jp/info/aossl/) all made major headway towards HTTPS in 2017. Because of this, we’ve seen HTTPS in Japan surge from 31 percent to 55 percent in the last year, measured via Chrome on Windows. We see similar upward trends in other regions—HTTPS is up from 50 percent to 66 percent in Brazil, and 59 percent to 73 percent in the U.S.!

## Ongoing efforts to bring encryption to everyone

To help site owners migrate (or originally create!) their sites on HTTPS, we want to make sure the process is as simple and cheap as possible. Let’s Encrypt is a free and automated certificate authority that makes securing your website cheap and easy. Google Chrome remains a Platinum sponsor of [Let’s Encrypt](https://letsencrypt.org/) in 2017, and has committed to continue that support next year.

Google also recently announced [managed SSL for Google App Engine](https://cloudplatform.googleblog.com/2017/09/introducing-managed-SSL-for-Google-App-Engine.html), and has started securing entire top-level Google domains like .foo and .dev [by default with HSTS](https://security.googleblog.com/2017/09/broadening-hsts-to-secure-more-of-web.html). These advances help make HTTPS automatic and painless, to make sure we’re moving towards a web that’s secure by default.

HTTPS is

[easier and cheaper](https://www.youtube.com/watch?v=e6DUrH56g14)than ever before, and it enables both the best performance the web offers and powerful new features that are too sensitive for HTTP. There’s never been a better time to migrate! Developers, check out our

[set-up guides](https://developers.google.com/web/fundamentals/security/encrypt-in-transit/why-https?hl=en)to get started.
