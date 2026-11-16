# Could machine learning save this sea cow?

Source: https://blog.google/innovation-and-ai/products/could-machine-learning-save-sea-cow

# Could machine learning save this sea cow?

[Peter Shanks](https://www.flickr.com/photos/botheredbybees/10082596173/in/photolist-gmXWz4-6RiBqE-dbF8qj-dbF8eG-8H3UZS-G65jz-vCemL4-vSpwaN-5Cm4K-7cFNEb-7x7PP4-7EnDwa-4ZWM5Y-7xbC7U-6wzUc8-6vQ2V-dbF6wi-8itCwR-rxsADk-qSV8Y1-5MZZb-6YZUWw-5in8wk-5ina1U-5ihZyr-5iibxX-5injFm-6eFME6-5irmL7-7r6eDL-4Cshex-6GZgnG-6GFBAd-7CCz69-dvmU1M-f5W3bU-gmXUN8-7CyLZ2-dbDYhV-aDmeVD-6F8SyE-dbDYc8-8X5D6b-dbFaxm-emc6z-7CCAx5-6F4J3v-5Xpene-6F8SmN-emc8i)(adjusted for clarity)

![Dugong - Peter Shanks.jpg](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Dugong_-_Peter_Shanks.width-100.format-webp.webp) 

It’s hard to imagine this adorable sea cow getting caught in a fishing net, or losing its home to coastal development. Unfortunately that’s what’s happening to many populations of large marine mammals around the world. It’s urgent—sea cows are under threat of extinction.

Sea cows might be cute, but it turns out they’re also really hard to keep track of. And keeping accurate data on populations is critical for conservation efforts.

For decades, scientists had to spend days peering out of small planes to count populations, which was expensive and sometimes hazardous. Dr. Amanda Hodgson of Murdoch University has helped to change that, using drones to take aerial photography of the ocean. But now that they can collect aerial photos remotely, there’s a new challenge: how can they find the sea cows in 45,000 photos?

Try it yourself—look for the sea cow in this image, which you can click to get in full resolution:

![Dugong - 30FWDF2F2\_DSC2458.JPG](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Dugong_-_30FWDF2F2_DSC2458.width-1200.format-webp.webp) 

Can’t find it? Hint: it’s in the middle of the lower-left quarter. Yes, that little gray smaller-than-fingernail-sized sliver. To see where it is, check out the image with the sea cow circled

![find\_the\_sea\_cow\_solution.jpg](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/find_the_sea_cow_solution.width-1200.format-webp.webp) 

Now, what if you had to do this manually on tens of thousands of images? It would really slow down research, and it wouldn’t scale to other regions and other species of sea mammals.

So Dr. Hodgson and team decided to apply a little magic: machine learning. She teamed up with Dr. Frederic Maire, a computer scientist at Queensland University of Technology. Using [TensorFlow](https://www.tensorflow.org/), the free open source machine learning platform that’s now been [out for exactly one year](http://research.googleblog.com/2016/11/celebrating-tensorflows-first-year.html), they built a detector that could learn to find sea cows in these photos automatically. (It’s a little like the image recognition that lets you search Google Photos for shots of particular dog species, or sunsets, or whatnot—but much more specialized for this scientific task.)

The results are encouraging: an early version of their detector could find 80% of the sea cows they’d found manually in images, and they expect to improve performance over time. This suggests the approach may scale well—not only for sea cows, but for other sea mammals such as humpback whales and certain dolphins as well. Eventually if they’re able to track these threatened populations on a large scale, conservationists have a much better shot at knowing how they’re impacted by human activities, and where it’s most urgent we protect their habitats. In a small way, machine learning might help save the humble sea cow.
