# Special delivery with Google Maps APIs

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/special-delivery-google-maps-apis

# Special delivery with Google Maps APIs

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/special-delivery-3.width-200.format-webp.webp) 

Customers [care about convenience](https://www.accenture.com/t00010101T000000__w__/ao-pt/_acnmedia/PDF-20/Accenture-Last-mile-disruptions-Retail-and-consumer-goods-new-delivery-models.pdf) and expect fast responses, so a company’s ability to provide “last mile delivery”—quick, on-demand delivery service—can make or break its relationship with a customer. Asia-Pacific companies that rely on last-mile service are tapping into the cloud’s ability to amass and analyze data–specifically, using [Google Maps](https://developers.google.com/maps/) to route drivers to the fastest path to a customer’s front door.

### Committing to delivery windows

[Swiggy](https://www.swiggy.com/), a local food delivery service based in India, delivers meals from restaurants in major cities like Bangalore and Delhi within a 40-minute delivery window. To make sure drivers can meet this commitment, Swiggy worked with Google partner Media Agility to integrate Google Maps APIs. Their application uses the [Google Maps Distance Matrix API](https://developers.google.com/maps/documentation/distance-matrix/) and [Google Maps Places API](https://developers.google.com/places/) to find and display only those restaurants that are within four to five kilometers of the customer. Once the customer places an order from one of the local restaurants, Swiggy uses the [Google Maps Directions API](https://developers.google.com/maps/documentation/directions/) to help drivers find directions to restaurants and customers.

![special-delivery-1](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/special-delivery-1.width-1200.format-webp.webp) 

Business is booming for Swiggy as a result of leveraging location data and the cloud to meet its delivery time commitment. Business has grown [25 percent per month](https://yourstory.com/2016/04/swiggy-growth-story/), and nearly 80 percent of orders come from repeat customers.

### Providing online estimates for delivery times

[Bigbasket](http://www.bigbasket.com/), India’s largest online food and grocery store, relies on mapping data too, but allows customers to choose a time window for delivery. For those who need their deliveries pronto, the company also offers an express service that delivers orders within 90 minutes.

When customers place orders on Bigbasket’s mobile app, they set their location on a Google map. The location determines the menu of products they are shown, as well as prices. Bigbasket used the [Google Maps Javascript API](https://developers.google.com/maps/documentation/javascript/) and worked with Google partner Media Agility to build a web-based app for the company’s backend that tracks all orders and delivery progress. Dispatchers use the [Google Maps Directions API](https://developers.google.com/maps/documentation/directions/) to match drivers with orders and customers, and the [Google Distance Matrix API](https://developers.google.com/maps/documentation/distance-matrix/) to estimate the time of arrival for deliveries.  The delivery recipe is working: Bigbasket has grown to four million customers, with more than one million orders every month.

### Improving driver productivity and efficiency

For [honestbee](https://honestbee.sg/), an online concierge and delivery service based in Singapore, the last-mile goal was to improve driver and dispatcher efficiency. Using Google Maps, honestbee created a web-based map that shows the locations of drivers and their pickup and dropoff destinations.

The company uses the [Google Distance Matrix API](https://developers.google.com/maps/documentation/distance-matrix/) to build a batching engine, which automates dispatching drivers, and optimizes pickup and dropoff points. In instances where deliveries are too complex to be automatically handled by the batching engine, dispatchers match drivers with customers using a web-based map built with the [Google Maps Javascript API.](https://developers.google.com/maps/documentation/javascript/)

![special-delivery-2](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/special-delivery-2.width-1200.format-webp.webp) 

Timely and speedy delivery plays a key role in customer satisfaction in today’s on-demand world. With accurate cloud-based mapping resources, merchants are finding ways to shave off precious minutes from last-mile delivery routes so customers keep coming back.
