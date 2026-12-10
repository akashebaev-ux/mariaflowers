# [mariaflowers](https://mariaflowers.art)

Developer: Azamat Kashebayev ([akashebaev-ux](https://www.github.com/akashebaev-ux))

[![GitHub commit activity](https://img.shields.io/github/commit-activity/t/akashebaev-ux/mariaflowers)](https://www.github.com/akashebaev-ux/mariaflowers/commits/main)
[![GitHub last commit](https://img.shields.io/github/last-commit/akashebaev-ux/mariaflowers)](https://www.github.com/akashebaev-ux/mariaflowers/commits/main)
[![GitHub repo size](https://img.shields.io/github/repo-size/akashebaev-ux/mariaflowers)](https://www.github.com/akashebaev-ux/mariaflowers)
[![badge](https://img.shields.io/badge/deployment-Heroku-purple)](https://mariaflowers-f9e87b4ebe6c.herokuapp.com)

## Project Introduction and Rationale

Maria Flowers is a full-stack e-commerce flower-delivery application designed to provide customers with a simple, convenient, and reliable way to order fresh flowers online.

The application allows users to browse and search a catalogue of flower arrangements, view detailed product information, personalise selected bouquets, add products to a shopping bag, select a preferred delivery date and time, provide recipient information, and complete their purchase securely using Stripe.

Registered customers have access to additional functionality, including saved delivery information and order history. Maria Flowers also includes a verified review system that allows eligible customers to rate purchased products, leave optional comments, upload review images, and interact with existing customer reviews. Connecting reviews to genuine completed purchases helps make the feedback displayed on the website more trustworthy.

From the business perspective, Maria Flowers provides administrators with tools to manage products, categories, customer orders, reviews, customer enquiries, and other application data. The application also integrates email notifications and the WhatsApp Business Cloud API to support communication relating to orders and customer enquiries.

### Project Rationale

I chose to develop Maria Flowers because purchasing flowers online involves requirements that go beyond those of a standard e-commerce transaction.

Flowers are often purchased for important occasions such as birthdays, anniversaries, celebrations, romantic occasions, weddings, or as gifts for people who may be located in another city or country. Customers therefore need confidence not only that their payment has been processed successfully, but also that the flowers will be delivered at the appropriate time and that the product they receive will meet their expectations.

This creates an additional trust requirement that is particularly important when a customer is ordering from a flower shop they have never used before.

The wider concept behind Maria Flowers is therefore based on reducing this uncertainty. The long-term aim is to develop the application into a marketplace where customers can place flower orders through Maria Flowers while approved flower shops fulfil those orders locally. Maria Flowers would provide the additional layer of trust, customer protection, and quality assurance around the transaction.

For the current project, I focused on building the e-commerce foundation required to support this concept. This includes product browsing, secure payments, delivery scheduling, recipient information, order management, customer communication, verified reviews, and post-purchase feedback.

The project was originally developed from Code Institute's **Boutique Ado** walkthrough project, which provided the foundation for standard e-commerce functionality such as product management, a shopping bag, checkout, Stripe payments, and customer profiles. I then adapted and extended this foundation to create Maria Flowers as a distinct flower-delivery application. A full overview of the functionality I added or significantly modified can be found in the [Custom Features and Enhancements](#custom-features-and-enhancements) section.

My custom development includes flower-specific branding and product presentation, bouquet customisation, delivery date and time selection, extended order functionality, automatic order completion, customer contact enquiries, WhatsApp Business integration, newsletter functionality, and a verified review system with ratings, comments, review images, and reactions.

Developing Maria Flowers allowed me to apply the core full-stack concepts covered throughout the Code Institute course while also extending the original walkthrough project with my own database models, business logic, integrations, validation, automated testing, responsive design, accessibility improvements, and user experience decisions.

![Maria Flowers responsive mockup](documentation/iamresponsive.png)

Source: [ChatGPT](https://chatgpt.com/) and [Google Chrome DevTools](https://developer.chrome.com/docs/devtools/)

> [!IMPORTANT]  
> The examples in these templates are strongly influenced by the Code Institute walkthrough project called "Boutique Ado".

## UX

### The 5 Planes of UX

#### 1. Strategy

**Purpose**

Maria Flowers is a B2C e-commerce flower shop designed to make ordering
fresh flowers online simple, convenient, and reliable.

The main purpose of the application is to allow customers to browse flower
arrangements, select products, choose appropriate delivery details, pay
securely online, and manage their orders through a responsive website.

The application also aims to build customer trust through verified reviews
and clear communication about delivery, refunds, privacy, and other store
policies.

**Primary User Needs**

Visitors need to be able to:

- Browse available flower arrangements without creating an account.
- Search for products using relevant keywords.
- Filter and sort products to find suitable flowers more quickly.
- View detailed product information, images, prices, and ratings.
- Understand delivery, refund, privacy, and purchasing policies.
- Contact Maria Flowers with questions or order enquiries.

Customers need to be able to:

- Register and log in securely.
- Add products to their shopping bag.
- Update or remove products before checkout.
- Select a delivery date.
- Select an available delivery time.
- Enter delivery and contact information.
- Complete payment securely through Stripe.
- Receive confirmation of their order.
- View previous orders from their profile.
- Leave a review when they meet the review eligibility requirements.
- Rate products and provide optional written feedback.
- Upload images with their reviews.
- Interact with existing customer reviews.

The site owner needs to be able to:

- Add new flower products.
- Edit existing products.
- Remove products that are no longer available.
- Organise products into appropriate categories.
- Manage customer orders.
- View customer enquiries.
- Manage customer reviews and uploaded content.
- Maintain the application through Django Admin.

**Business Goals**

The main business goals of Maria Flowers are to:

- Provide an easy way for customers to order flowers online.
- Convert website visitors into paying customers.
- Present flower arrangements professionally through high-quality imagery.
- Make delivery date and time part of the purchasing experience.
- Build trust through reviews connected to genuine customer orders.
- Improve communication through email and WhatsApp.
- Encourage repeat purchases through customer accounts and order history.
- Create a scalable platform that can support additional delivery and
  customer-service functionality in the future.

#### 2. Scope

The scope of Maria Flowers was determined by the requirements of an
e-commerce flower-delivery business and the needs identified during the
strategy stage.

**Core E-commerce Functionality**

The application provides:

- Product catalogue.
- Product detail pages.
- Product categories.
- Product search.
- Product filtering.
- Product sorting.
- Shopping bag.
- Quantity management.
- Secure Stripe checkout.
- Order creation.
- Order confirmation.
- Confirmation emails.
- Customer profiles.
- Order history.

**Maria Flowers Custom Functionality**

To adapt the original e-commerce foundation specifically for a flower
business, additional functionality was implemented, including:

- Delivery date selection.
- Delivery time-slot selection.
- Flower-specific product categories and presentation.
- Verified customer reviews.
- 1–5 star ratings.
- Optional review comments.
- Review image uploads.
- Review reactions.
- Product rating aggregation.
- Customer contact enquiries stored in the database.
- WhatsApp Business Cloud API integration.
- Customer-facing delivery and refund policies.
- Privacy Policy.
- Terms & Conditions.
- FAQ page.
- Custom 404 page.

**Content Requirements**

Product pages provide customers with information such as:

- Product name.
- Product image.
- Description.
- Price.
- Category.
- Customer rating information where available.

The checkout process collects information required to complete a flower
delivery, including:

- Customer name.
- Email address.
- Phone number.
- Delivery address.
- Delivery date.
- Delivery time.
- Order contents.
- Payment information through Stripe.

#### 3. Structure

The structure of Maria Flowers was designed around a straightforward
e-commerce journey.

The main customer journey is:

1. The visitor arrives on the Maria Flowers home page.
2. The visitor browses the flower catalogue or searches for a product.
3. Products can be filtered or sorted to make discovery easier.
4. The visitor opens an individual product page.
5. The customer selects a product and adds it to the shopping bag.
6. The customer reviews the contents of the bag.
7. The customer proceeds to checkout.
8. Delivery and contact information is provided.
9. The customer selects a delivery date and time.
10. Payment is securely processed through Stripe.
11. The customer receives an order confirmation.
12. Registered customers can access the order through their profile.
13. When the order meets the review requirements, the customer can submit
    feedback.

The application's main areas are organised into separate Django apps,
including:

- `home` – homepage, contact and general customer-facing content.
- `products` – product catalogue, product details, searching and sorting.
- `bag` – shopping bag functionality.
- `checkout` – orders, payments, delivery information and review
  functionality.
- `profiles` – saved customer information and order history.

This separation helps keep the codebase organised while maintaining clear
relationships between the different parts of the customer journey.


#### 4. Skeleton

The skeleton plane focuses on how content, navigation, forms, buttons, and
other interface elements are arranged on individual pages.

Maria Flowers uses a responsive layout so that the interface adapts to
different screen sizes.

On larger screens:

- The full navigation menu is displayed.
- Products are displayed across multiple columns.
- The homepage hero section makes use of the wider viewport.
- Account, search, and shopping-bag controls remain easily accessible.

On smaller screens:

- Navigation changes to a compact mobile layout.
- Product grids use fewer columns.
- Hero content is reorganised vertically.
- Images scale according to the available width.
- Buttons and form controls remain large enough for touch interaction.
- Page spacing is reduced to make better use of limited screen space.

The checkout forms are structured to keep related customer and delivery
information together and to guide the customer toward payment.

Wireframes were created for the major pages before or during development to
help define the placement of interface elements across mobile, tablet, and
desktop layouts.

**[Wireframes](#wireframes)** (see below)

#### 5. Surface

**Visual Design Elements**
- **[Colours](#colour-scheme)** (see below)
- **[Typography](#typography)** (see below)

### Colour Scheme

The Maria Flowers colour scheme was selected to create an elegant, modern
and romantic visual identity suitable for a premium flower boutique.

Purple is the primary brand colour and is used throughout the application
for branding, buttons, headings, links and interactive elements. Lighter
purple and neutral tones are used to create contrast while allowing the
flower photography to remain the main visual focus.

[ImageColorPicker.com](https://imagecolorpicker.com/) was used to identify
and select colours for the website.


![MariaFlowers Colour Palette](documentation/colours.png)

| Colour | Hex | Usage |
| --- | --- | --- |
| Primary Purple | `#6d0b83` | Branding, buttons, links and key UI elements |
| Dark Purple | `#520863` | Headings, hover states and emphasis |
| Light Purple | `#f3e8f6` | Highlighted areas and subtle backgrounds |
| Background | `#fffafd` | Main page background |
| White | `#ffffff` | Cards, forms and navigation |
| Main Text | `#2f2531` | Primary body text |
| Muted Text | `#6c6570` | Secondary information |
| Border | `#eadced` | Cards, forms and interface borders |
| Black | `#111111` | High-contrast interface elements |

The colours are stored as CSS custom properties, helping maintain a
consistent colour scheme throughout the application.

**Source:** [ImageColorPicker.com](https://imagecolorpicker.com/)


### Typography

The typography for Maria Flowers was selected using
[Google Fonts](https://fonts.google.com/).

The website uses two primary typefaces: **Cormorant Garamond** and **Lato**.

#### Cormorant Garamond

Cormorant Garamond is an elegant serif typeface used for prominent visual
elements throughout Maria Flowers.

It is used for:

- Maria Flowers branding
- Page headings
- Hero headings
- Product titles
- Footer branding

The following font weights are loaded:

- `500` – Medium
- `600` – Semi-bold
- `700` – Bold

Its serif design complements the floral and boutique character of the
website and helps distinguish headings from functional interface text.

#### Lato

Lato is used as the primary body and interface typeface.

It is used for:

- Body text
- Navigation
- Buttons
- Forms
- Product information
- Search controls
- Delivery information
- Customer account elements

The following font weights are loaded:

- `300` – Light
- `400` – Regular
- `700` – Bold
- `900` – Black

Lato was selected because its clean sans-serif appearance remains readable
at smaller sizes and provides a clear contrast with the more decorative
Cormorant Garamond headings.

Fallback fonts are also defined in the CSS so that text remains readable if
Google Fonts cannot be loaded.

**Source:** [Google Fonts](https://fonts.google.com/)

## Wireframes

To follow responsive design best practices, wireframes were created for three main screen sizes: mobile, tablet, and desktop/laptop.

The wireframes were designed using [Balsamiq](https://balsamiq.com/wireframes) and were used to plan the structure, layout, navigation, and placement of key interface elements before development.

### Mobile Wireframes

The mobile wireframes show how the Maria Flowers website is structured for smaller screens.

![Maria Flowers Mobile Wireframes](documentation/Mobile.png)

### Tablet Wireframes

The tablet wireframes demonstrate how the layout adapts to medium-sized screens while maintaining clear navigation and usability.

![Maria Flowers Tablet Wireframes](documentation/Tablet.png)

### Desktop / Laptop Wireframes

The desktop and laptop wireframes show the planned layout for larger screens, including the main navigation, product catalogue, product details, shopping bag, checkout, authentication, and other key pages.

![Maria Flowers Desktop and Laptop Wireframes](documentation/Laptop.png)

## User Stories

| Target | Expectation | Outcome | Priority |
| --- | --- | --- | --- |
| As a Site Owner | I can set up the MariaFlowers project | so that I have the foundation for the flower e-commerce website | Must Have |
| As a Site Owner | I can rebrand Boutique Ado as MariaFlowers | so that the website has its own flower-shop identity | Must Have |
| As a Site User | I can browse flower categories | so that I can easily find the type of flowers I want | Must Have |
| As a Site User | I can view flower product details | so that I can make an informed purchasing decision | Must Have |
| As a Site User | I can select bouquet options | so that I can personalise my flower order | Should Have |
| As a Site Admin | I can manage flower products | so that I can keep the product catalogue accurate and up to date | Must Have |
| As a Site User | I can search and filter flowers | so that I can quickly find suitable products | Should Have |
| As a Customer | I can update my shopping bag | so that I can change quantities or remove products before checkout | Must Have |
| As a Customer | I can enter my customer information | so that the flower shop has the information required to process my order | Should Have |
| As a Customer | I can enter recipient information | so that flowers can be delivered to the correct person | Must Have |
| As a Customer | I can choose a delivery date and time | so that my flowers arrive when I want them | Must Have |
| As a Customer | I can add a greeting card message | so that I can include a personal message with the flowers | Could Have |
| As a Customer | I can review my order before payment | so that I can check that my order details are correct | Must Have |
| As a Customer | I can pay securely with Stripe | so that I can safely complete my purchase online | Must Have |
| As a Site Owner | I can store WhatsApp messages | so that communication related to orders can be recorded | Should Have |
| As a Flower Shop | I can receive paid orders | so that I can begin preparing confirmed customer orders | Must Have |
| As a Flower Shop | I can send WhatsApp responses | so that I can communicate with customers about their orders | Could Have |
| As a Customer | I can leave ratings and reviews | so that I can share my experience with other customers | Must Have |
| As a Customer | I can track my order status | so that I know the progress of my flower order | Should Have |
| As a Site Admin | I can manage orders through Django Admin | so that I can efficiently process and maintain customer orders | Must Have |
| As a Site User | I can subscribe to the newsletter | so that I can receive news, promotions and updates | Could Have |
| As a Site User | I can contact the flower shop | so that I can ask questions or get assistance | Should Have |
| As a Customer | I can have a taxi automatically booked for delivery | so that my flower order can be delivered without manual booking | Won't Have |
| As a Customer | I can track my delivery using live GPS | so that I can see where my flower delivery is | Won't Have |
| As a Customer | I can build a custom bouquet | so that I can create a personalised flower arrangement | Won't Have |
| As a Site User | I can view flower care instructions | so that I know how to keep the flowers fresh for longer | Won't Have |
| As a Customer | I can choose whether to include a vase | so that I can customise how my flowers are presented | Won't Have |
| As a Customer | I can choose a wrapping option | so that I can personalise the presentation of my bouquet | Won't Have |
| As a Flower Shop | I can upload bouquet preparation videos | so that customers can see their flowers being prepared | Won't Have |


### MoSCoW Prioritisation

The user stories were prioritised using the **MoSCoW method**:

- **Must Have** – Essential functionality required for the core e-commerce experience.
- **Should Have** – Important functionality that improves the customer experience but is not essential to the core purchasing process.
- **Could Have** – Desirable functionality that provides additional value when development time allows.
- **Won't Have** – Features that are outside the scope of the current release and may be considered for future development.

## Features

### Existing Features

| Feature | Notes | Screenshot |
| --- | --- | --- |
| User Registration | Users can create a MariaFlowers account using Django Allauth. Registration allows customers to maintain a profile and access their order history. | ![User Registration](documentation/Registration.png) |
| Login | Registered customers can securely log in to access their profile, saved delivery information, and previous orders. | ![Login](documentation/Login.png) |
| Logout | Authenticated customers can securely log out of their MariaFlowers account. | ![Logout](documentation/Logout.png) |
| Flower Catalogue | Customers can browse the available bouquets and flower products. Products display an image, name, price, category, and rating information to help customers choose a suitable bouquet. | ![Flower Catalogue](documentation/Flower_Catalogue.png) |
| Search and Filter | Customers can search for flowers and filter products by category, making it easier to find suitable bouquets. Products can also be sorted to improve catalogue navigation. | ![Search and Filter](documentation/Search_and_Filter.png) |
| Product Details | Each flower product has a dedicated page containing its image, name, description, price, category, rating, and available purchasing options. | ![Product Details](documentation/Product_Details.png) |
| Bouquet Options | Customers can select available bouquet options before adding a product to their shopping bag. This allows the order to be customised where options are available. | ![Bouquet Options](documentation/Bouquet_Options.png) |
| Add to Bag | Customers can select a quantity and add a bouquet to their shopping bag before proceeding to checkout. | ![Add to Bag](documentation/Add_to_Bag.png) |
| Shopping Bag | Customers can review the products they intend to purchase, update quantities, remove products, and see the order total before checkout. | ![Shopping Bag](documentation/Shopping_Bag.png) |
| Customer Information | During checkout, customers provide the personal and contact information required to process their order. | ![Customer Information](documentation/Customer_Info.png) |
| Delivery Information | MariaFlowers supports sending flowers to another person by allowing the customer to provide the delivery information. | ![Delivery Information](documentation/Delivery_Information.png) |
| Delivery Date and Time | Customers can select a delivery date and an exact delivery time, at least 1 hour from the time of ordering. | ![Delivery Date and Time](documentation/Delivery_Date_and_Time.png) |
| Greeting Card | Customers can add an optional personal greeting card message to their flower order, allowing bouquets to be personalised for occasions such as birthdays and celebrations. | ![Greeting Card](documentation/Greeting_Card.png) |
| Review | Customers can submit a product review only after the order has been confirmed and paid, and once the delivery date has passed. This prevents reviews from being left before the customer has actually received the order and helps ensure that feedback comes from verified purchases. | ![Order Review](documentation/Order_Review.png) |
| Stripe Payment | Stripe is integrated into the checkout process to allow customers to securely enter their card details and pay for their flower order online. | ![Stripe Payment](documentation/Stripe_Payment.png) |
| Order Confirmation | After a successful checkout, customers receive an order confirmation containing their order number and purchase details. A confirmation email is also sent to provide a permanent record of the order. | ![Order Confirmation](documentation/Order_Confirmation.png) |
| Customer Profile | Registered customers have a profile where they can store default delivery information and access information associated with their account. | ![Customer Profile](documentation/Customer_Profile.png) |
| Order History | Registered customers can view their previous MariaFlowers orders from their profile, allowing them to review earlier purchases and their order information. | ![Order History](documentation/Order_History.png) |
| Order Status | Orders support status information so that customers can follow the progress of their flower order through the fulfilment process. | ![Order Status](documentation/Order_Status.png) |
| Ratings and Reviews | Customers can leave a rating from 1 to 5 and an optional written review for eligible completed orders. This allows customers to share their experience while helping other users make purchasing decisions. | ![Ratings and Reviews](documentation/Ratings_and_Reviews.png) |
| Review Images | The review system supports customer images, allowing customers to provide visual feedback about received flower orders. | ![Review Images](documentation/Review_Images.png) |
| Review Reactions | Registered users can react to customer reviews, allowing additional interaction with feedback submitted by customers. | ![Review Reactions](documentation/Review_Reactions.png) |
| Product Management | Authorised administrators can add, edit, and delete flower products, allowing the MariaFlowers catalogue to be maintained without changing the source code. | ![Product Management](documentation/Product_Management.png) |
| Order Management | Administrators can view and manage customer orders, providing a central location for handling order information and fulfilment. | ![Order Management](documentation/Order_Management.png) |
| WhatsApp Order Integration | MariaFlowers integrates with the WhatsApp Business Cloud API to support communication between the website and flower shop. Paid order information can be sent to the flower shop through WhatsApp. | ![WhatsApp Order Integration](documentation/WhatsApp_API.png) |
| Contact Form | Visitors can contact MariaFlowers through a dedicated contact form. The form collects information such as name, email, phone number, subject, optional order reference, and message. | ![Contact Form](documentation/Contact_Form.png) |
| Contact Notifications | Contact form submissions can generate email and WhatsApp notifications, helping the flower shop respond to customer enquiries. | ![Contact Notifications](documentation/Contact_Notifications.png) |
| Newsletter | Visitors can subscribe with their email address to receive future MariaFlowers news and promotional information. | ![Newsletter](documentation/Newsletter.png) |
| FAQ | A dedicated FAQ page provides answers to common customer questions and reduces the need to contact the flower shop for basic information. | ![FAQ](documentation/FAQ.png) |
| Privacy Policy | A dedicated Privacy Policy page explains how MariaFlowers handles customer information and privacy. | ![Privacy Policy](documentation/Privacy_Policy.png) |
| Terms & Conditions | The Terms & Conditions page provides customers with information about the rules and conditions that apply when using MariaFlowers and placing orders. | ![Terms and Conditions](documentation/Terms_Conditions.png) |
| Delivery Policy | A dedicated Delivery Policy explains the conditions associated with flower delivery. | ![Delivery Policy](documentation/Delivery_Policy.png) |
| Refund Policy | The Refund Policy provides customers with information about refunds, returns, bouquet replacements, and issues with their orders. | ![Refund Policy](documentation/Refund_Policy.png) |
| User Feedback Messages | Django messages provide immediate feedback after important actions such as adding products to the bag, updating the bag, submitting forms, or completing other operations. | ![User Feedback](documentation/User_Feedback.png) |
| Responsive Design | MariaFlowers uses a responsive layout so that customers can browse flowers, manage their shopping bag, and place orders from desktop, tablet, and mobile devices. | ![Responsive Design](documentation/iamresponsive.png) |
| Social Media Links | Social media links are provided through the website footer, giving customers additional ways to discover or communicate with MariaFlowers. | ![Social Media](documentation/Social_Media.png) |
| Default Product Image | When a product does not have an uploaded image, MariaFlowers displays a branded default product image instead of showing a broken or empty image area. | ![Default Product Image](documentation/default-product-image.png) |
| Special Offers | The Special Offers page allows customers to view products that have been added to the promotional deals category. It can be accessed directly from the main navigation menu. | ![Special Offers](documentation/special-offer.png) |
| Delete Product Confirmation | When an administrator chooses to delete a product, a confirmation page is displayed before permanent deletion. The administrator can cancel the action or confirm that the product should be permanently removed. | ![Delete Product Confirmation](documentation/delete-product-confirmation.png) |
| Custom 404 Page | A custom 404 page is displayed when a visitor attempts to access a page that does not exist, maintaining the MariaFlowers design instead of displaying a generic server error page. | ![404 Page](documentation/404.png) |
| Custom 500 Page | A custom 500 Internal Server Error page is displayed when an unexpected server-side error occurs, providing users with a MariaFlowers-branded error message and a link back to the homepage instead of Django's generic server error page. | ![500 Page](documentation/validation/500.png) |
| Heroku Deployment | MariaFlowers is deployed to Heroku, making the application publicly accessible and providing a production environment for the Django application. | ![Heroku Deployment](documentation/Heroku.png) |


### Future Features

The following features are planned as potential future improvements to MariaFlowers. These features would expand the delivery, customisation, communication, and customer experience capabilities of the platform.

- **Automatic Taxi Booking**: Integrate MariaFlowers with a delivery or taxi service API so that a courier can automatically be requested when a bouquet is ready for delivery.

- **Live GPS Delivery Tracking**: Allow customers to track their flower delivery in real time from their order page, providing better visibility of the delivery process and estimated arrival.

- **Custom Bouquet Builder**: Allow customers to create personalised bouquets by selecting flower types, colours, quantities, and other available options.

- **Vase Selection**: Give customers the option to add a vase to their flower order directly from the product page.

- **Additional Wrapping Options**: Allow customers to choose between different bouquet wrapping styles and materials when customising their order.

- **Wishlist**: Allow registered customers to save favourite bouquets to their account so they can easily find and purchase them later.

- **Discount Codes and Promotional Offers**: Allow MariaFlowers administrators to create promotional codes that customers can apply during checkout.

- **Favourite / Repeat Order**: Allow returning customers to quickly reorder a bouquet from their previous order history.

- **Flower Recommendations**: Recommend similar bouquets or complementary products based on the flower product currently being viewed.

- **Occasion-Based Recommendations**: Help customers find appropriate bouquets by occasion, such as birthdays, anniversaries, weddings, Valentine's Day, Mother's Day, or other celebrations.

- **Delivery Notifications**: Send customers automatic notifications when important order events occur, such as when an order is confirmed, the bouquet is being prepared, the courier has collected it, and the delivery has been completed.

- **WhatsApp Customer Updates**: Extend the existing WhatsApp integration so customers can receive order status updates and other important information directly through WhatsApp.

- **Advanced Flower Shop Dashboard**: Develop a dedicated dashboard where flower shops can manage incoming orders, update order statuses, upload bouquet preparation videos, and review customer requests without relying entirely on Django Admin.

- **Inventory Management**: Track the availability of flowers and products so unavailable bouquets can automatically be marked as out of stock.

- **Mobile Application**: Develop dedicated iOS and Android applications if the platform grows sufficiently to justify a native mobile experience.

--- 

## Custom Features and Enhancements

Maria Flowers was developed using the Code Institute **Boutique Ado** walkthrough project as its initial foundation. The original project was substantially adapted and extended to create a flower e-commerce application with additional functionality specific to flower ordering and delivery.

The following features were added or significantly modified beyond the original Boutique Ado project:

| Feature | Description |
| --- | --- |
| Maria Flowers Rebranding | Rebranded the Boutique Ado project into Maria Flowers, including branding, navigation, content, product catalogue, imagery and styling. |
| Flower Product Catalogue | Replaced the original clothing-focused catalogue with flower products, bouquets and flower-specific categories. |
| Bouquet Options | Added flower-specific product options to allow customers to personalise bouquet orders. |
| Delivery Date Selection | Added functionality allowing customers to choose a delivery date for their flower order. |
| Delivery Time Selection | Customers choose an exact delivery time, at least 1 hour from now; the bag page lets them change it before paying. |
| Recipient Information | Added recipient details to the checkout process so flowers can be delivered to a person other than the purchaser. |
| Greeting Card Messages | Added an optional greeting card message that customers can include with their flower order. |
| Order Status System | Added order statuses to allow orders to be tracked through the fulfilment process. |
| Automatic Order Completion | Added custom logic that automatically marks orders as completed after the delivery date has passed. |
| Ratings and Reviews | Added customer ratings and reviews for completed orders. |
| Review Validation | Restricted reviews so they can only be submitted for eligible completed orders. |
| Review Images | Added functionality allowing images to be associated with customer reviews. |
| Helpful Review Reactions | Added reactions that allow authenticated users to mark reviews as helpful while preventing duplicate reactions. |
| WhatsApp Integration | Added WhatsApp Business Cloud API integration for flower-shop order communication. |
| Paid Order Notifications | Added functionality to send WhatsApp notifications when an order has been successfully paid. |
| WhatsApp Message Storage | Added database storage for WhatsApp messages and their delivery status. |
| Duplicate Message Prevention | Added logic to prevent the same paid-order WhatsApp notification from being sent more than once. |
| Contact Form | Added a custom contact page allowing visitors to contact Maria Flowers. |
| Contact Email Notifications | Added email notifications for submitted contact messages. |
| Contact WhatsApp Notifications | Added WhatsApp notifications for contact form submissions. |
| Newsletter Subscription | Added newsletter subscription functionality with subscriber information stored in the database. |
| Flower Search and Filtering | Adapted product search, filtering and sorting for the Maria Flowers catalogue. |
| Order History Enhancements | Extended customer order history with delivery information, order status and review availability. |
| Custom Django Admin | Extended Django Admin functionality to support flower products, customer orders and additional Maria Flowers models. |
| Legal and Information Pages | Added Privacy Policy, Terms and Conditions, Delivery Policy, Refund Policy, FAQ, About and Contact pages. |
| Custom Error Pages | Added customised error handling and error pages consistent with Maria Flowers branding. |
| Responsive Design Improvements | Added and refined responsive styling for mobile, tablet and desktop layouts. |
| Accessibility Improvements | Improved heading structure, navigation markup, ARIA usage and HTML validity following accessibility testing. |
| Performance Improvements | Optimised front-end assets, images, CSS and external resources following Lighthouse testing. |
| Multi-Language Support | Added a language dropdown to the header so the whole site can be viewed in English, Russian or Kazakh, including product names and descriptions, account pages, messages, order confirmation emails and the legal pages. |

These changes transformed the original Boutique Ado foundation into a specialised flower-ordering application designed around the requirements of Maria Flowers.


### Translations

The site is available in English, Russian and Kazakh. The visitor's choice is stored in a cookie, so page URLs are the same in every language.

- Interface text is marked with `{% trans %}` / `{% blocktrans %}` in templates and `gettext` in Python. The Russian and Kazakh translations live in `locale/<language>/LC_MESSAGES/django.po`.
- Product and category translations are entered in the product form (or Django admin) in the `name_ru`, `name_kk`, `description_ru`, `description_kk`, `friendly_name_ru` and `friendly_name_kk` fields. When a translation is empty, the English text is shown.
- The long information pages (FAQ, About, Privacy Policy, Terms & Conditions, Delivery Policy and Refund Policy) have a full translated copy in `templates/ru/` and `templates/kk/`. Update these copies whenever the English page changes.
- Kazakh country names are kept in `countries_locale/`, because django-countries does not include Kazakh.

After changing any translatable text, update and compile the catalogues and commit both the `.po` and `.mo` files:

```bash
python manage.py makemessages -l ru -l kk -e html,txt,py --ignore=.venv --ignore=staticfiles
# translate the new entries in locale/ru and locale/kk, then:
python manage.py compilemessages --ignore=.venv
```

### Custom Code

A detailed overview of the models, business logic, and functionality added beyond the original Code Institute Boutique Ado walkthrough can be found in the [Maria Flowers Custom Code Documentation](documentation/custom-code/CUSTOM_CODE.md).

---

## Tools & Technologies

| Tool / Tech | Use |
| --- | --- |
| [![badge](https://img.shields.io/badge/Markdown_Builder-grey?logo=markdown&logoColor=000000)](https://markdown.2bn.dev) | Generate README and TESTING templates. |
| [![badge](https://img.shields.io/badge/Git-grey?logo=git&logoColor=F05032)](https://git-scm.com) | Version control. (`git add`, `git commit`, `git push`) |
| [![badge](https://img.shields.io/badge/GitHub-grey?logo=github&logoColor=181717)](https://github.com) | Secure online code storage. |
| [![badge](https://img.shields.io/badge/VSCode-grey?logo=htmx&logoColor=007ACC)](https://code.visualstudio.com) | Local IDE for development. |
| [![badge](https://img.shields.io/badge/HTML-grey?logo=html5&logoColor=E34F26)](https://en.wikipedia.org/wiki/HTML) | Main site content and layout. |
| [![badge](https://img.shields.io/badge/CSS-grey?logo=css&logoColor=1572B6)](https://en.wikipedia.org/wiki/CSS) | Design and layout. |
| [![badge](https://img.shields.io/badge/JavaScript-grey?logo=javascript&logoColor=F7DF1E)](https://www.javascript.com) | User interaction on the site. |
| [![badge](https://img.shields.io/badge/Python-grey?logo=python&logoColor=3776AB)](https://www.python.org) | Back-end programming language. |
| [![badge](https://img.shields.io/badge/Heroku-grey?logo=heroku&logoColor=430098)](https://www.heroku.com) | Hosting the deployed back-end site. |
| [![badge](https://img.shields.io/badge/Bootstrap-grey?logo=bootstrap&logoColor=7952B3)](https://getbootstrap.com) | Front-end CSS framework for modern responsiveness and pre-built components. |
| [![badge](https://img.shields.io/badge/Django-grey?logo=django&logoColor=092E20)](https://www.djangoproject.com) | Python framework for the site. |
| [![badge](https://img.shields.io/badge/PostgreSQL-grey?logo=postgresql&logoColor=4169E1)](https://www.postgresql.org) | Relational database management. |
| [![badge](https://img.shields.io/badge/Stripe-grey?logo=stripe&logoColor=008CDD)](https://stripe.com) | Online secure payments of e-commerce products/services. |
| [![badge](https://img.shields.io/badge/Gmail_API-grey?logo=gmail&logoColor=EA4335)](https://mail.google.com) | Sending emails in my application. |
| [![badge](https://img.shields.io/badge/AWS_S3-grey?logo=amazons3&logoColor=569A31)](https://aws.amazon.com/s3) | Online static file storage. |
| [![badge](https://img.shields.io/badge/Leaflet-grey?logo=leaflet&logoColor=199900)](https://leafletjs.com) | Free open-source interactive map. |
| [![badge](https://img.shields.io/badge/Font_Awesome-grey?logo=fontawesome&logoColor=528DD7)](https://fontawesome.com) | Icons. |
| [![badge](https://img.shields.io/badge/ChatGPT-grey?logo=openai&logoColor=75A99C)](https://chat.openai.com) | Help debug, troubleshoot, and explain things. |
| [![badge](https://img.shields.io/badge/W3Schools-grey?logo=w3schools&logoColor=04AA6D)](https://www.w3schools.com) | Tutorials/Reference Guide |
| [![badge](https://img.shields.io/badge/Semrush-grey?logo=semrush&logoColor=FF642D)](https://www.semrush.com/) | Technical SEO auditing, duplicate metadata checks, broken URL detection, and Site Health analysis. |

---

## Database Design

### Data Model

An Entity Relationship Diagram (ERD) was created to visualise the database
structure of Maria Flowers and the relationships between the main Django
models.

The project retains the core e-commerce structure originally based on
Boutique Ado, including users, profiles, products, categories, orders and
order line items. This structure was then extended with custom models and
business logic developed specifically for Maria Flowers.

The most important custom additions include:

- `Review`
- `ReviewImage`
- `ReviewReaction`
- `ContactMessage`
- Delivery date and delivery time information added to the order workflow
- Additional flower and bouquet customisation fields

The ERD was created using
[dbdiagram.io](https://dbdiagram.io/) and DBML.

![Maria Flowers ERD](documentation/ERD.png)

**Source:** [dbdiagram.io](https://dbdiagram.io/)


### Model Relationships

The main database relationships are:

- A Django `User` has one `UserProfile`.
- A `UserProfile` can be associated with multiple `Order` records.
- A `Category` can contain multiple `Product` records.
- An `Order` can contain multiple `OrderLineItem` records.
- Each `OrderLineItem` references one `Product`.
- An eligible `Order` can be associated with a customer `Review`.
- A `Review` can contain related `ReviewImage` records.
- A `Review` can receive `ReviewReaction` records from authenticated users.
- `ContactMessage` stores customer enquiries independently so that submitted
  messages remain available to site administration.


### Mermaid ERD

I have also used [Mermaid](https://mermaid.live/) to provide an interactive representation of the main Maria Flowers database relationships.

```mermaid
erDiagram

    User {
        int id PK
        varchar username
        varchar email
        varchar password
    }

    UserProfile {
        int id PK
        varchar default_phone_number
        varchar default_street_address1
        varchar default_street_address2
        varchar default_town_or_city
        varchar default_county
        varchar default_postcode
        varchar default_country
    }

    Category {
        int id PK
        varchar name
        varchar friendly_name
    }

    Product {
        int id PK
        varchar sku
        varchar name
        text description
        decimal price
        decimal rating
        varchar image_url
        image image
    }

    Order {
        int id PK
        varchar order_number
        varchar full_name
        varchar email
        varchar phone_number
        varchar country
        varchar postcode
        varchar town_or_city
        varchar street_address1
        varchar street_address2
        varchar county
        date delivery_date
        varchar delivery_time
        datetime date
        decimal delivery_cost
        decimal order_total
        decimal grand_total
        text original_bag
        varchar stripe_pid
        boolean is_paid
        datetime paid_at
        varchar status
    }

    OrderLineItem {
        int id PK
        int extra_flowers
        int quantity
        varchar greeting_message
        decimal lineitem_total
    }

    Review {
        int id PK
        int rating
        text comment
        datetime created_at
        datetime updated_at
    }

    ReviewImage {
        int id PK
        image image
        datetime uploaded_at
    }

    ReviewReaction {
        int id PK
        datetime created_at
    }

    ContactMessage {
        int id PK
        varchar name
        varchar email
        varchar phone
        varchar subject
        varchar order_reference
        text message
    }

    NewsletterSubscriber {
        int id PK
        varchar email
        datetime subscribed_at
    }

    User ||--|| UserProfile : has
    UserProfile ||--o{ Order : places

    Category ||--o{ Product : contains

    Order ||--|{ OrderLineItem : contains
    Product ||--o{ OrderLineItem : included_in

    OrderLineItem ||--o| Review : receives

    Review ||--o{ ReviewImage : contains
    Review ||--o{ ReviewReaction : receives
    UserProfile ||--o{ ReviewReaction : creates
```

## Agile Development Process

The MariaFlowers project was developed using an Agile approach. GitHub Projects, GitHub Issues, Milestones, User Stories, Acceptance Criteria, and MoSCoW prioritisation were used to organise and track the development process.

The project was divided into development sprints, with related User Stories grouped into milestones. Each User Story represented a requirement from the perspective of a customer, visitor, or administrator and included Acceptance Criteria where appropriate.

Throughout development, User Stories were moved through the project board according to their current status. Priorities were also reviewed as the project developed, allowing features to be re-prioritised when technical, business, or external dependencies were identified.

### GitHub Projects

[GitHub Projects](https://www.github.com/akashebaev-ux/mariaflowers/projects) was used as the main Agile project management tool for MariaFlowers.

The project board provided a visual overview of development and allowed User Stories to be moved through the following workflow:

- **Backlog** – functionality that had been identified but had not yet been started.
- **ToDo** – User Stories ready to be implemented.
- **In Progress** – functionality currently being developed or tested.
- **Done** – completed User Stories that satisfied their Acceptance Criteria.

This Kanban-style workflow made it possible to monitor development progress and distinguish between completed functionality, work in progress, and features planned for future development.

![MariaFlowers GitHub Project Board](documentation/roadmap-1.png)

As development progressed, completed User Stories were moved into the **Done** column. The project board also displays the MoSCoW priority and relevant sprint associated with each User Story.

![MariaFlowers Completed Project Items](documentation/roadmap-done.png)

### User Stories and Acceptance Criteria

Features were planned as User Stories from the perspective of the intended user.

A typical User Story followed the structure:

> **As a** user, **I can** perform an action, **so that** I can achieve a particular goal.

Acceptance Criteria were added to User Stories where appropriate to define the requirements that needed to be satisfied before the story could be considered complete.

For example, the **Choose a delivery date and time** User Story required customers to be able to:

- select an available delivery date;
- select an available delivery time;
- avoid selecting dates in the past;
- save the selected delivery date and time with their order.

Once the Acceptance Criteria had been satisfied and the functionality had been tested, the User Story could be closed and moved to **Done** on the GitHub Project board.

![User Story and Acceptance Criteria](documentation/user-story-acceptance-criteria.png)

### GitHub Issues

[GitHub Issues](https://www.github.com/akashebaev-ux/mariaflowers/issues) was used to create and manage User Stories, development tasks, and planned functionality.

Issues were assigned MoSCoW priority labels and, where appropriate, associated with a development sprint or future implementation milestone.

This provided a record of both functionality completed during the project and functionality intentionally retained for future development.

#### Open Issues

Open Issues represent functionality that was not completed within the current project iteration or was intentionally retained for future implementation.

These include potential enhancements such as:

- Custom Bouquet Builder;
- Live GPS Delivery Tracking;
- Automatic Taxi Booking;
- bouquet preparation videos;
- vase options;
- wrapping options;
- flower care instructions.

Keeping these features as Issues provides a documented development backlog that can be used if MariaFlowers is developed further.

![MariaFlowers Open Issues](documentation/open-issues.png)

#### Closed Issues

Closed Issues represent User Stories whose required functionality was successfully implemented during development.

These include core MariaFlowers functionality such as:

- project setup and rebranding;
- browsing flower categories;
- viewing product details;
- bouquet options;
- product management;
- searching and filtering products;
- shopping bag management;
- customer information;
- recipient information;
- delivery date and time selection;
- greeting card messages;
- order review;
- Stripe payment;
- WhatsApp integration;
- ratings and reviews;
- order management through Django Admin;
- order status functionality;
- contact functionality;
- newsletter subscription.

The Closed Issues therefore provide evidence of the functionality delivered during the development process.

![MariaFlowers Closed Issues Part 1](documentation/closed-issues-1.png)

![MariaFlowers Closed Issues Part 2](documentation/closed-issues-2.png)

### Milestones and Sprints

GitHub Milestones were used to divide development into manageable stages and group related User Stories around specific development objectives.

The project was developed incrementally rather than attempting to implement all functionality at the same time.

For example:

- **Sprint 1 – Project Setup & Product Catalogue** focused on transforming the original Boutique Ado project into MariaFlowers and establishing the flower catalogue and core product functionality.
- **Sprint 2 – Shopping & Checkout** focused on shopping bag functionality, customer and recipient information, delivery scheduling, greeting card options, order review, and payment functionality.
- **Sprint 3** focused on additional order functionality, administration, WhatsApp integration, order status, and customer reviews.
- **Sprint 4** focused on additional customer-facing functionality such as contact and newsletter features.
- Features outside the scope of the current project iteration were retained for **Future Implementations**.

Using milestones helped divide a relatively large e-commerce project into smaller development stages and provided a clear record of the functionality targeted during each stage.

![MariaFlowers GitHub Milestones](documentation/gh-milestones.png)

### MoSCoW Prioritisation

MoSCoW prioritisation was used to determine the importance of each User Story and to control the scope of the project.

GitHub labels were applied to Issues so that the priority of each User Story could also be seen directly from the Issues list and project board.

The following priorities were used:

- **Must Have** – essential functionality required for the core MariaFlowers e-commerce experience.
- **Should Have** – important functionality that provides significant value but is not essential to the basic operation of the application.
- **Could Have** – desirable functionality that could be implemented if development time and project scope allowed.
- **Won't Have** – functionality intentionally excluded from the current iteration because of scope, development priorities, technical dependencies, or requirements that could not be realistically completed within the current project environment.

Examples of **Must Have** functionality include product management, browsing flower categories, shopping bag management, delivery date selection, Stripe payment, customer reviews, and administrative order management.

Examples of **Should Have** functionality include search and filtering, customer information, order tracking, and contact functionality.

Examples of **Could Have** functionality include greeting card messages, newsletter subscription, and additional WhatsApp functionality.

Features such as Live GPS Delivery Tracking, Automatic Taxi Booking, the Custom Bouquet Builder, and other functionality requiring additional services or a real operational environment were classified as **Won't Have** for the current iteration and retained for possible future implementation.

### Changes to Priorities During Development

The MoSCoW priorities were not treated as fixed throughout development. Priorities were reviewed as the project progressed and more information became available about the technical and practical requirements of individual features.

This allowed the project scope to be adjusted while maintaining focus on delivering the core MariaFlowers e-commerce functionality.

One example of this process was the **Upload bouquet preparation videos** User Story.

#### Bouquet Preparation Videos – Should Have to Won't Have

The **Upload bouquet preparation videos** User Story was originally classified as a **Should Have** feature.

The intended functionality was to allow a preparation video to be associated with a customer's order so that the customer could see their bouquet during the preparation process.

During development, this User Story was reviewed and reclassified from **Should Have** to **Won't Have** for the current project iteration.

The decision was made because the complete feature depends on a real operational flower shop workflow.

For the feature to work as intended:

1. A real customer must place an order.
2. The flower shop must receive and process the order.
3. A florist must physically prepare the customer's bouquet.
4. A preparation video must be recorded for that specific order.
5. The video must be associated with the correct customer order.
6. The customer must then be able to access the preparation video.

Although the application could technically be extended to store and display order-related videos, realistically completing and testing the entire workflow would require genuine orders, physical bouquet preparation, and an operational flower shop.

Creating an artificial preparation video only to demonstrate the feature would not accurately test the intended real-world business process.

For this reason, the feature was deliberately moved from **Should Have** to **Won't Have** rather than being presented as completed functionality.

The User Story remains documented as a future implementation and could be reconsidered when MariaFlowers operates within a real flower shop environment where the complete order fulfilment process can be tested.

This re-prioritisation demonstrates the Agile nature of the development process: project requirements were reviewed throughout implementation and adjusted according to feasibility, dependencies, available resources, and business requirements.

### Future Development Backlog

Features classified as **Won't Have** were not removed from the project planning process.

Instead, they remain documented as future development opportunities. This ensures that ideas identified during development are retained while preventing non-essential or externally dependent functionality from affecting completion of the core project.

Examples include:

- Bouquet Preparation Videos;
- Live GPS Delivery Tracking;
- Automatic Taxi Booking;
- Custom Bouquet Builder;
- additional bouquet customisation options;
- vase selection where applicable;
- other functionality requiring external services or a fully operational flower shop.

This approach allowed development to remain focused on delivering a functional e-commerce application while maintaining a clear roadmap for possible future expansion.

## Ecommerce Business Model

The current Maria Flowers application operates as a **Business-to-Consumer (B2C) e-commerce application**, allowing customers to browse flower products, customise selected bouquets, provide recipient and delivery information, and complete payments securely through Stripe.

However, the long-term business vision for Maria Flowers is to develop the platform into a **quality-assured international flower marketplace** connecting customers with approved local flower shops.

In this marketplace model, customers would place and pay for their orders through Maria Flowers rather than completing transactions directly with individual flower shops. The selected partner flower shop would prepare and deliver the physical bouquet, while Maria Flowers would manage the marketplace transaction and provide an additional layer of quality assurance, customer protection, and accountability.

The intended transaction model is:

**Customer → Maria Flowers Marketplace → Approved Local Flower Shop → Recipient**

This model would allow a customer in one country to order flowers for somebody in another country without requiring flowers to be physically shipped internationally. Instead, an approved flower shop located near the recipient would prepare and deliver the order locally.

Maria Flowers would therefore act as the trusted intermediary between the customer and the flower shop.

### Value Proposition

The main value provided by Maria Flowers would not simply be access to flowers.

Customers would primarily use the marketplace because Maria Flowers provides **trust, quality assurance, and customer protection** around the transaction.

Ordering flowers online can involve uncertainty, particularly when a customer is ordering from a flower shop they have never used before or sending flowers to somebody in another city or country.

Customers may be concerned about whether:

- The flowers will be fresh.
- The delivered bouquet will match the product shown online.
- The arrangement will be professionally prepared.
- The correct flowers and quantities will be used.
- The delivery will arrive on the agreed date and time.
- Appropriate substitutions will be made if a particular flower is unavailable.
- The flower shop will respond appropriately if something goes wrong.

Maria Flowers is intended to reduce these concerns by establishing quality and service standards that participating flower shops would be required to follow.

Rather than requiring customers to independently investigate and trust individual flower shops, customers would be able to trust the Maria Flowers marketplace.

> **The flower shop provides the flowers. Maria Flowers provides the guarantee.**

### Customer Guarantee

Customer protection would be a central part of the future Maria Flowers marketplace.

Customers would complete their transactions through Maria Flowers with the expectation that the marketplace stands behind the quality of the order.

If a partner flower shop failed to meet the required quality or service standards, Maria Flowers would take responsibility for resolving the issue with the customer rather than requiring the customer to deal with the flower shop alone.

Depending on the circumstances, possible resolutions could include:

- A replacement bouquet.
- A partial refund.
- A full refund.
- Marketplace credit.
- A discount on a future purchase.
- Complimentary flowers or another appropriate gift.

This guarantee would form an important part of the value customers receive when completing their transaction through Maria Flowers.

### Flower Shop Quality and Accountability

Flower shops participating in the future marketplace would be required to meet defined Maria Flowers standards for product quality, presentation, delivery, and customer service.

Partner performance could be evaluated using information such as:

- Verified customer ratings and reviews.
- Customer complaints.
- Product quality issues.
- Order accuracy.
- Delivery performance.
- Order cancellations.
- Refund requests.
- Replacement requests.
- Repeated failure to meet marketplace requirements.

Where a partner flower shop repeatedly failed to meet the required standards, Maria Flowers could apply contractual quality-control measures.

Depending on the severity and frequency of the problem, these measures could include:

- Formal warnings.
- Responsibility for customer compensation.
- Contractual financial penalties.
- Reduced marketplace visibility.
- Temporary suspension.
- Permanent removal from the marketplace.

These measures would help protect customers and maintain trust in the Maria Flowers brand.

### Revenue Model

The current Maria Flowers application demonstrates direct flower purchases completed securely through Stripe.

In the future marketplace model, customers would continue to complete their transactions through Maria Flowers, while local partner flower shops would fulfil the physical orders.

Maria Flowers could generate revenue primarily through a **marketplace commission or service fee** applied to transactions completed through the platform.

A future transaction could operate as follows:

1. A customer selects and orders flowers through Maria Flowers.
2. The customer completes payment through the Maria Flowers marketplace.
3. Maria Flowers confirms the transaction and routes the order to an approved flower shop located near the recipient.
4. The flower shop prepares and delivers the bouquet.
5. Maria Flowers retains an agreed marketplace commission or service fee.
6. The remaining amount is settled with the partner flower shop according to the marketplace agreement.

The value provided by Maria Flowers would therefore extend beyond simply facilitating the sale of flowers.

The marketplace could provide:

- Secure payment processing.
- Access to approved flower shops.
- Quality assurance.
- Customer protection.
- Order management.
- Customer support.
- Dispute resolution.
- Verified customer reviews.
- Partner performance monitoring.
- Compensation where agreed marketplace standards are not met.

Customers would therefore be paying not only for the physical flowers, but also for the confidence that Maria Flowers stands behind the transaction.

### Target Customers

Maria Flowers is intended for customers who want a convenient and reliable way to purchase or send flowers while reducing the uncertainty involved in ordering from an unfamiliar flower shop.

Potential customers include:

- Customers purchasing flowers for birthdays and celebrations.
- Customers sending flowers to friends, partners, family members, or colleagues.
- Customers purchasing flowers for anniversaries and romantic occasions.
- Customers sending flowers to recipients in another city or country.
- Customers who prefer ordering flowers online rather than visiting a physical flower shop.
- Customers who value quality assurance when making an online purchase.
- Customers who want additional protection if an order does not meet expectations.
- Customers who prefer completing the entire transaction through one trusted marketplace.
- Customers who do not want to independently research individual flower shops before placing an order.

A particularly important future customer group is people sending flowers internationally.

For example, a customer living in Sweden could order flowers through Maria Flowers for a recipient living in France. Instead of shipping fresh flowers from Sweden to France, Maria Flowers could route the order to an approved flower shop located near the recipient.

This would allow Maria Flowers to operate internationally while keeping flower preparation and delivery local.

### Flower Shop Partners

Flower shops would represent the second side of the future Maria Flowers marketplace.

Partner flower shops could benefit from:

- Access to additional customers.
- International customer demand.
- Increased online visibility.
- Customer acquisition through the Maria Flowers platform.
- Secure online payment infrastructure.
- Order-management tools.
- Customer communication functionality.
- Verified customer reviews.
- Marketplace reputation.
- Reduced need to independently market to customers in other countries.

In return, participating flower shops would be expected to comply with Maria Flowers standards relating to product quality, presentation, order accuracy, delivery, and customer service.

The aim would be to create a network of reliable flower shops where customers can trust the **Maria Flowers brand regardless of which local florist ultimately fulfils the order**.

### Customer Engagement

Maria Flowers includes several features designed to support customer engagement and encourage customers to return to the platform.

Registered customers can access their order history and account information, while the verified ratings and reviews functionality allows eligible customers to share their experiences after completed purchases.

The review system is particularly important to the future marketplace concept because customer feedback could help both customers and Maria Flowers evaluate the performance and reliability of flower-shop partners.

A newsletter subscription feature also allows visitors to provide their email address to receive future information about promotions, new flower collections, platform developments, and seasonal campaigns.

In the future marketplace model, customer retention would be based not only on individual flower purchases but also on trust in the **Maria Flowers guarantee**.

A customer who has successfully used Maria Flowers should be able to return to the platform when sending flowers to a different recipient, city, or country without needing to independently research the local flower shop fulfilling each new order.

### Social Media Marketing

Social media forms an important part of the potential marketing strategy for Maria Flowers.

Links to social platforms are provided through the website footer, allowing customers to discover and interact with the Maria Flowers brand through additional channels.

Platforms such as **Facebook, Instagram and TikTok** could be used to showcase:

- Flower arrangements.
- New collections.
- Seasonal bouquets.
- Customer experiences.
- Partner flower shops.
- Quality standards.
- Verified customer reviews.
- Successful deliveries.
- Promotional campaigns.
- Customer-protection guarantees.

Because flowers are highly visual products, image and video-based social media content can be particularly effective for attracting potential customers.

Social media could also be used to communicate the main Maria Flowers value proposition: customers are not simply choosing a bouquet from an unfamiliar flower shop, but completing their transaction through a marketplace that provides additional quality assurance and customer protection.

This could help build recognition of **Maria Flowers as the trusted brand behind the transaction**, regardless of which approved flower shop fulfils the physical order.

### Email Marketing

The Maria Flowers newsletter provides an additional digital marketing channel that can be used to maintain communication with both previous customers and potential future customers.

Visitors can voluntarily subscribe by entering their email address through the newsletter form.

The mailing list could be used to communicate:

- New flower collections.
- Seasonal bouquets.
- Promotional offers and discounts.
- Valentine's Day, Mother's Day and other seasonal campaigns.
- New marketplace locations or partner flower shops.
- New products and services.
- Customer guarantee information.
- Important business or delivery updates.

Email marketing can also help strengthen trust in the Maria Flowers brand by reminding customers that the platform provides more than access to flower products. Future campaigns could communicate the quality standards, customer protection measures, verified reviews, and marketplace guarantee offered through Maria Flowers.

This creates an opportunity to maintain relationships with previous and potential customers rather than relying exclusively on customers discovering the website again independently.

### Customer Retention

Maria Flowers is designed not only to support individual flower purchases but also to encourage customers to return to the platform for future orders.

Features such as customer accounts, order history, verified ratings and reviews, newsletter subscriptions, and social media links provide opportunities to maintain longer-term relationships with customers.

In the future marketplace model, customer retention would depend particularly on trust in the **Maria Flowers guarantee**.

A customer who has successfully completed an order through Maria Flowers should be able to return to the platform when ordering flowers for another occasion, recipient, city, or country without having to independently research and evaluate a different local flower shop each time.

The aim is for customers to develop trust in the **Maria Flowers brand itself**, even when different approved flower shops fulfil individual orders.

Customer loyalty could therefore be supported through:

- Consistent quality standards.
- Reliable delivery.
- Verified customer reviews.
- Clear customer protection.
- Fast resolution of complaints.
- Replacement or compensation where appropriate.
- Promotional offers.
- Newsletter campaigns.
- Repeat-order functionality.
- A consistent purchasing experience across different locations.

Together, these features support the wider Maria Flowers marketplace strategy by combining online flower purchases with customer engagement, quality assurance, customer protection, and opportunities for repeat business.


---

## SEO & Marketing

### Keywords

Keyword research was carried out to identify words and phrases relevant to the current Maria Flowers website and its target customers.

The website content naturally uses flower-related keywords throughout headings, product descriptions, navigation, product categories, and customer-facing information.

Some of the main terms used throughout the website include:

- **Fresh flowers**
- **Flowers**
- **Flower arrangements**
- **Bouquets**
- **Beautiful bouquets**
- **Flower delivery**
- **Birthdays**
- **Anniversaries**
- **Celebrations**
- **Gifts**
- **Special offers**

These terms are relevant to the products and services currently presented on Maria Flowers and help search engines understand the purpose of the website.

Both short-tail and more descriptive keyword phrases are used naturally within the site's content rather than being repeatedly inserted purely for search-engine purposes.

I used [Wordtracker](https://www.wordtracker.com) to explore keyword-related information and gain a better understanding of search competition, keyword difficulty, backlinks, and opportunities for future SEO development.

### Technical SEO Audit

I used [Semrush](https://www.semrush.com/) Site Audit to analyse the deployed Maria Flowers website for technical SEO issues.

The audit was used to identify problems including:

- Duplicate page titles.
- Duplicate meta descriptions.
- Duplicate URLs.
- Broken URLs.
- Technical SEO warnings.

An earlier audit identified a large number of duplicate pages because both the `www` and non-`www` versions of the Maria Flowers domain were accessible.

![Initial Semrush SEO issues](documentation/seo/semrush-initial-duplicate-issues.png)

The initial audit reported:

- 82 duplicate title issues.
- 82 duplicate content issues.
- 82 duplicate meta-description issues.
- 1 page returning a 4XX status code.

For example:

- `https://www.mariaflowers.art/products/6/`
- `https://mariaflowers.art/products/6/`

A custom Django middleware was implemented to permanently redirect requests from:

`https://www.mariaflowers.art`

to the canonical domain:

`https://mariaflowers.art`

This prevents the same page from being available through both domain versions and reduces duplicate content and metadata issues.

After implementing the redirect and improving page titles and meta descriptions across the website, a new Semrush audit reported a **Site Health score of 89%**.

![Semrush Site Audit](documentation/seo/semrush-site-audit.png)

The audit also showed that the number of duplicate title issues had been substantially reduced.

The remaining duplicate title and meta-description reports relate mainly to product catalogue URLs generated through filtering and sorting functionality.

Examples include:

- `/products/?category=Roses`
- `/products/?category=Peonies`
- `/products/?category=Gifts`
- `/products/?sort=price&direction=asc`
- `/products/?sort=rating&direction=desc`

These URLs are intentionally generated by the catalogue functionality and represent filtered or sorted variations of the main Products page.

![Semrush Duplicate Title URLs](documentation/seo/semrush-duplicate-title-urls.png)

The remaining query-parameter duplication was reviewed and accepted as a known SEO limitation for the current project release.

A future improvement could include implementing a more advanced canonical URL strategy for filtered and sorted catalogue pages.

### SEO Metadata

Unique page titles and meta descriptions were added to the main pages of the website to provide search engines with more relevant information about each page.

Examples include:

- `Flowers & Bouquets | MariaFlowers`
- `About MariaFlowers | Our Quality Promise`
- `Delivery Policy | MariaFlowers`
- `Returns & Refunds | MariaFlowers`
- `Privacy Policy | MariaFlowers`
- `Secure Checkout | MariaFlowers`

Dynamic product pages use the product name within the page title.

For example:

`Mixed White Peonies and Gerbera Bouquet | MariaFlowers`

Pages that contain private, transactional, account-related, or administrative information are marked with:

```html
<meta name="robots" content="noindex, nofollow">
```

This is used for pages such as:

- Shopping Bag.
- Checkout.
- Order confirmation.
- Customer profile.
- Review submission.
- Login and account-management pages.
- Product administration pages.

This helps prevent pages that are not intended to appear in search results from being indexed.

### Future SEO Strategy

The long-term vision for Maria Flowers is to develop the application into an international quality-assured flower marketplace. If this marketplace functionality is implemented in the future, the SEO strategy would also expand to reflect the new services provided by the platform.

Future SEO development could include:

- Country-specific flower-delivery pages.
- City-specific landing pages.
- Approved flower-shop partner pages.
- International flower-delivery content.
- Multilingual content.
- Structured data for products and reviews.
- Improved canonical URL handling.
- Location-specific search optimisation.

### Future Backlink Strategy

Backlinks would also form an important part of the future SEO strategy.

As Maria Flowers develops into a marketplace, real approved flower-shop partners could link from their own websites to Maria Flowers or to their marketplace profile.

For example, a participating florist could display an **Official Maria Flowers Partner** link on its website.

This would create genuine and relevant backlinks from businesses operating directly within the flower industry.

Additional future backlink opportunities could include:

- Partner flower-shop websites.
- Florist directories.
- Wedding planners and venues.
- Hotels.
- Event organisers.
- Gift websites.
- Flower-related blogs and publications.
- Relevant business directories.

The aim would be to build backlinks naturally through genuine commercial relationships rather than using unrelated or low-quality links purely to increase backlink numbers.

### Sitemap

I've used [XML-Sitemaps](https://www.xml-sitemaps.com) to generate a sitemap.xml file. This was generated using my deployed site URL: https://mariaflowers-f9e87b4ebe6c.herokuapp.com

After it finished crawling the entire site, it created a [sitemap.xml](sitemap.xml), which I've downloaded and included in the repository.

### Robots

I've created the [robots.txt](robots.txt) file at the root-level. Inside, I've included the default settings:

```txt
User-agent: *
Disallow:
Sitemap: https://mariaflowers-f9e87b4ebe6c.herokuapp.com/sitemap.xml
```

Further links for future implementation:
- [Google search console](https://search.google.com/search-console)
- [Creating and submitting a sitemap](https://developers.google.com/search/docs/advanced/sitemaps/build-sitemap)
- [Managing your sitemaps and using sitemaps reports](https://support.google.com/webmasters/answer/7451001)
- [Testing the robots.txt file](https://support.google.com/webmasters/answer/6062598)


---

### Social Media Marketing

Social media platforms were created for Maria Flowers to build brand awareness, engage with potential customers, promote products, and drive traffic to the e-commerce website.

Maria Flowers has a presence on **Facebook, Instagram, and TikTok**. These platforms were selected because they provide access to a large audience and are particularly suitable for visual marketing, allowing the business to showcase flower arrangements, special offers, customer orders, and other promotional content.

Consistent Maria Flowers branding is used across the social media accounts, including the business name, logo, flower imagery, and links to the Maria Flowers website where appropriate.

#### Facebook

A Facebook business page was created for Maria Flowers. Facebook can be used to share product promotions, photographs, business updates, special offers, and links to the website. It also provides an additional way for customers to discover and interact with the business.

![Maria Flowers Facebook Page](documentation/facebook.png)

#### Instagram

An Instagram business profile was created to showcase Maria Flowers products through visual content. Instagram is particularly suitable for a flower business because bouquets, arrangements, seasonal collections, and promotional campaigns can be presented through posts, stories, and reels.

The Maria Flowers website is also linked from the Instagram profile, helping direct social media visitors to the online store.

![Maria Flowers Instagram Profile](documentation/instagram.png)

#### TikTok

A TikTok account was created for Maria Flowers to expand the brand's social media presence and reach customers through short-form video content. TikTok can be used for bouquet presentations, flower-arranging videos, new product launches, seasonal campaigns, and other engaging promotional content.

![Maria Flowers TikTok Profile](documentation/tiktok.png)

Together, these social media channels support the Maria Flowers digital marketing strategy by increasing brand visibility, encouraging customer engagement, and creating additional routes for potential customers to reach the e-commerce website.

### Newsletter Marketing

MariaFlowers includes a newsletter subscription feature that allows visitors
to subscribe to future marketing communications directly from the website.

The newsletter form is available in the website footer, allowing visitors to
enter their email address without creating an account. Django form validation
is used to reject invalid email addresses, while successful subscriptions are
stored in the database.

A custom `NewsletterSubscriber` model is used to store subscriber information:

```python
class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
```


## Testing

> [!NOTE]  
> For all testing, please refer to the [TESTING.md](TESTING.md) file.

## Deployment

The live deployed application can be found deployed on [Heroku](https://mariaflowers-f9e87b4ebe6c.herokuapp.com) or [Maria Flowers](www.mariaflowers.art).

### Heroku Deployment

This project uses [Heroku](https://www.heroku.com), a platform as a service (PaaS) that enables developers to build, run, and operate applications entirely in the cloud.

Deployment steps are as follows, after account setup:

- Select **New** in the top-right corner of your Heroku Dashboard, and select **Create new app** from the dropdown menu.
- Your app name must be unique, and then choose a region closest to you (EU or USA), then finally, click **Create App**.
- From the new app **Settings**, click **Reveal Config Vars**, and set your environment variables to match your private `env.py` file.

> [!IMPORTANT]  
> This is a sample only; you would replace the values with your own if cloning/forking my repository.

| Key | Value |
| --- | --- |
| `AWS_ACCESS_KEY_ID` | user-inserts-own-aws-access-key-id |
| `AWS_SECRET_ACCESS_KEY` | user-inserts-own-aws-secret-access-key |
| `DATABASE_URL` | user-inserts-own-postgres-database-url |
| `DISABLE_COLLECTSTATIC` | 1 (*this is temporary, and can be removed for the final deployment*) |
| `EMAIL_HOST_PASS` | user-inserts-own-gmail-api-key |
| `EMAIL_HOST_USER` | user-inserts-own-gmail-email-address |
| `SECRET_KEY` | any-random-secret-key |
| `STRIPE_PUBLIC_KEY` | user-inserts-own-stripe-public-key |
| `STRIPE_SECRET_KEY` | user-inserts-own-stripe-secret-key |
| `STRIPE_WH_SECRET` | user-inserts-own-stripe-webhook-secret |
| `USE_AWS` | True |

Heroku needs some additional files in order to deploy properly.

- [requirements.txt](requirements.txt)
- [Procfile](Procfile)
- [.python-version](.python-version)

You can install this project's **[requirements.txt](requirements.txt)** (*where applicable*) using:

- `pip3 install -r requirements.txt`

If you have your own packages that have been installed, then the requirements file needs updated using:

- `pip3 freeze --local > requirements.txt`

The **[Procfile](Procfile)** can be created with the following command:

- `echo web: gunicorn app_name.wsgi > Procfile`
- *replace `app_name` with the name of your primary Django app name; the folder where `settings.py` is located*

The **[.python-version](.python-version)** file tells Heroku the specific version of Python to use when running your application.

- `3.12` (or similar)

For Heroku deployment, follow these steps to connect your own GitHub repository to the newly created app:

Either (*recommended*):

- Select **Automatic Deployment** from the Heroku app.

Or:

- In the Terminal/CLI, connect to Heroku using this command: `heroku login -i`
- Set the remote for Heroku: `heroku git:remote -a app_name` (*replace `app_name` with your app name*)
- After performing the standard Git `add`, `commit`, and `push` to GitHub, you can now type:
	- `git push heroku main`

The project should now be connected and deployed to Heroku!

### PostgreSQL

This project uses a [Code Institute PostgreSQL Database](https://dbs.ci-dbs.net) for the Relational Database with Django.

> [!CAUTION]
> - PostgreSQL databases by Code Institute are only available to CI Students.
> - You must acquire your own PostgreSQL database through some other method if you plan to clone/fork this repository.
> - Code Institute students are allowed a maximum of 8 databases.
> - Databases are subject to deletion after 18 months.

To obtain my own Postgres Database from Code Institute, I followed these steps:

- Submitted my email address to the CI PostgreSQL Database link above.
- An email was sent to me with my new Postgres Database.
- The Database connection string will resemble something like this:
    - `postgres://<db_username>:<db_password>@<db_host_url>/<db_name>`
- You can use the above URL with Django; simply paste it into your `env.py` file and Heroku Config Vars as `DATABASE_URL`.

### Amazon AWS

This project uses [AWS](https://aws.amazon.com) to store media and static files online, due to the fact that Heroku doesn't persist this type of data.

Once you've created an AWS account and logged-in, follow these series of steps to get your project connected. Make sure you're on the **AWS Management Console** page.

#### S3 Bucket

- Search for **S3**.
- Create a new bucket, give it a name (e.g. matching your Heroku app name), and choose the region closest to you.
- Uncheck **Block all public access**, and acknowledge that the bucket will be public (*required* for it to work on Heroku).
- From **Object Ownership**, make sure to have **ACLs enabled**, and **Bucket owner preferred** selected.
- From the **Properties** tab, turn on static website hosting, and type `index.html` and `error.html` in their respective fields, then click **Save**.
- From the **Permissions** tab, paste in the following CORS configuration:

	```shell
	[
		{
			"AllowedHeaders": [
				"Authorization"
			],
			"AllowedMethods": [
				"GET"
			],
			"AllowedOrigins": [
				"*"
			],
			"ExposeHeaders": []
		}
	]
	```

- Copy your **ARN** string.
- From the **Bucket Policy** tab, select the **Policy Generator** link, and use the following steps:
	- Policy Type: **S3 Bucket Policy**
	- Effect: **Allow**
	- Principal: `*`
	- Actions: **GetObject**
	- Amazon Resource Name (ARN): **paste-your-ARN-here**
	- Click **Add Statement**
	- Click **Generate Policy**
	- Copy the entire Policy, and paste it into the **Bucket Policy Editor**

		```shell
		{
			"Id": "Policy1234567890",
			"Version": "2012-10-17",
			"Statement": [
				{
					"Sid": "Stmt1234567890",
					"Action": [
						"s3:GetObject"
					],
					"Effect": "Allow",
					"Resource": "arn:aws:s3:::your-bucket-name/*"
					"Principal": "*",
				}
			]
		}
		```

	- Before you click "Save", add `/*` to the end of the Resource key in the Bucket Policy Editor (*like above*).
	- Click **Save**.
- From the **Access Control List (ACL)** section, click "Edit" and enable **List** for **Everyone (public access)**, and accept the warning box.
	- If the edit button is disabled, you need to change the **Object Ownership** section above to **ACLs enabled** (*mentioned above*).

#### IAM

Back on the AWS Services Menu, search for and open **IAM** (Identity and Access Management). Once on the IAM page, follow these steps:

- From **User Groups**, click **Create New Group**.
	- Suggested Name: `group-mariaflowers` (*group + the project name*)
- Tags are optional, but you must click it to get to the **review policy** page.
- From **User Groups**, select your newly created group, and go to the **Permissions** tab.
- Open the **Add Permissions** dropdown, and click **Attach Policies**.
- Select the policy, then click **Add Permissions** at the bottom when finished.
- From the **JSON** tab, select the **Import Managed Policy** link.
	- Search for **S3**, select the `AmazonS3FullAccess` policy, and then **Import**.
	- You'll need your ARN from the S3 Bucket copied again, which is pasted into "Resources" key on the Policy.

		```shell
		{
			"Version": "2012-10-17",
			"Statement": [
				{
					"Effect": "Allow",
					"Action": "s3:*",
					"Resource": [
						"arn:aws:s3:::your-bucket-name",
						"arn:aws:s3:::your-bucket-name/*"
					]
				}
			]
		}
		```
	
	- Click **Review Policy**.
	- Suggested Name: `policy-mariaflowers` (*policy + the project name*)
	- Provide a description:
		- "Access to S3 Bucket for mariaflowers static files."
	- Click **Create Policy**.
- From **User Groups**, click your "group-mariaflowers".
- Click **Attach Policy**.
- Search for the policy you've just created ("policy-mariaflowers") and select it, then **Attach Policy**.
- From **User Groups**, click **Add User**.
	- Suggested Name: `user-mariaflowers` (*user + the project name*)
- For "Select AWS Access Type", select **Programmatic Access**.
- Select the group to add your new user to: `group-mariaflowers`
- Tags are optional, but you must click it to get to the **review user** page.
- Click **Create User** once done.
- You should see a button to **Download .csv**, so click it to save a copy on your system.
	- **IMPORTANT**: once you pass this page, you cannot come back to download it again, so do it immediately!
	- This contains the user's **Access key ID** and **Secret access key**.
	- `AWS_ACCESS_KEY_ID` = **Access key ID**
	- `AWS_SECRET_ACCESS_KEY` = **Secret access key**

#### Final AWS Setup

- If Heroku Config Vars has `DISABLE_COLLECTSTATIC` still, this can be removed now, so that AWS will handle the static files.
- Back within **S3**, create a new folder called: `media`.
- Select any existing media images for your project to prepare them for being uploaded into the new folder.
- Under **Manage Public Permissions**, select **Grant public read access to this object(s)**.
- No further settings are required, so click **Upload**.

### Stripe API

This project uses [Stripe](https://stripe.com) to handle the ecommerce payments.

Once you've created a Stripe account and logged-in, follow these series of steps to get your project connected.

- From your Stripe dashboard, click to expand the "Get your test API keys".
- You'll have two keys here:
	- `STRIPE_PUBLIC_KEY` = Publishable Key (starts with **pk**)
	- `STRIPE_SECRET_KEY` = Secret Key (starts with **sk**)

As a backup, in case users prematurely close the purchase-order page during payment, we can include Stripe Webhooks.

- From your Stripe dashboard, click **Developers**, and select **Webhooks**.
- From there, click **Add Endpoint**.
	- `https://mariaflowers-f9e87b4ebe6c.herokuapp.com/checkout/wh/`
- Click **receive all events**.
- Click **Add Endpoint** to complete the process.
- You'll have a new key here:
	- `STRIPE_WH_SECRET` = Signing Secret (Wehbook) Key (starts with **wh**)

### Gmail API

This project uses [Gmail](https://mail.google.com) to handle sending emails to users for purchase order confirmations.

Once you've created a Gmail (Google) account and logged-in, follow these series of steps to get your project connected.

- Click on the **Account Settings** (cog icon) in the top-right corner of Gmail.
- Click on the **Accounts and Import** tab.
- Within the section called "Change account settings", click on the link for **Other Google Account settings**.
- From this new page, select **Security** on the left.
- Select **2-Step Verification** to turn it on. (*verify your password and account*)
- Once verified, select **Turn On** for 2FA.
- Navigate back to the **Security** page, and you'll see a new option called **App passwords** (*search for it at the top, if not*).
- This might prompt you once again to confirm your password and account.
- Select **Mail** for the app type.
- Select **Other (Custom name)** for the device type.
    - Any custom name, such as "Django" or `mariaflowers`
- You'll be provided with a 16-character password (API key).
    - Save this somewhere locally, as you cannot access this key again later!
    - If your 16-character password contains *spaces*, make sure to remove them entirely.
    - `EMAIL_HOST_PASS` = user's 16-character API key
    - `EMAIL_HOST_USER` = user's own personal Gmail email address


### Local Development

This project can be cloned or forked in order to make a local copy on your own system.

For either method, you will need to install any applicable packages found within the [requirements.txt](requirements.txt) file.

- `pip3 install -r requirements.txt`.

You will need to create a new file called `env.py` at the root-level, and include the same environment variables listed above from the Heroku deployment steps.

> [!IMPORTANT]  
> This is a sample only; you would replace the values with your own if cloning/forking my repository.


Sample `env.py` file:

```python
import os

os.environ.setdefault("AWS_ACCESS_KEY_ID", "user-inserts-own-aws-access-key-id")
os.environ.setdefault("AWS_SECRET_ACCESS_KEY", "user-inserts-own-aws-secret-access-key")
os.environ.setdefault("DATABASE_URL", "user-inserts-own-postgres-database-url")
os.environ.setdefault("EMAIL_HOST_PASS", "user-inserts-own-gmail-host-api-key")
os.environ.setdefault("EMAIL_HOST_USER", "user-inserts-own-gmail-email-address")
os.environ.setdefault("SECRET_KEY", "any-random-secret-key")
os.environ.setdefault("STRIPE_PUBLIC_KEY", "user-inserts-own-stripe-public-key")
os.environ.setdefault("STRIPE_SECRET_KEY", "user-inserts-own-stripe-secret-key")
os.environ.setdefault("STRIPE_WH_SECRET", "user-inserts-own-stripe-webhook-secret")  # only if using Stripe Webhooks

# local environment only (do not include these in production/deployment!)
os.environ.setdefault("DEBUG", "True")
os.environ.setdefault("DEVELOPMENT", "True")
```

Once the project is cloned or forked, in order to run it locally, you'll need to follow these steps:

- Start the Django app: `python3 manage.py runserver`
- Stop the app once it's loaded: `CTRL+C` (*Windows/Linux*) or `⌘+C` (*Mac*)
- Make any necessary migrations: `python3 manage.py makemigrations --dry-run` then `python3 manage.py makemigrations`
- Migrate the data to the database: `python3 manage.py migrate --plan` then `python3 manage.py migrate`
- Create a superuser: `python3 manage.py createsuperuser`
- Load fixtures (*if applicable*): `python3 manage.py loaddata file-name.json` (*repeat for each file*)
- Everything should be ready now, so run the Django app again: `python3 manage.py runserver`

If you'd like to backup your database models, use the following command for each model you'd like to create a fixture for:

- `python3 manage.py dumpdata your-model > your-model.json`
- *repeat this action for each model you wish to backup*
- **NOTE**: You should never make a backup of the default *admin* or *users* data with confidential information.

#### Cloning

You can clone the repository by following these steps:

1. Go to the [GitHub repository](https://www.github.com/akashebaev-ux/mariaflowers).
2. Locate and click on the green "Code" button at the very top, above the commits and files.
3. Select whether you prefer to clone using "HTTPS", "SSH", or "GitHub CLI", and click the "copy" button to copy the URL to your clipboard.
4. Open "Git Bash" or "Terminal".
5. Change the current working directory to the location where you want the cloned directory.
6. In your IDE Terminal, type the following command to clone the repository:
	- `git clone https://www.github.com/akashebaev-ux/mariaflowers.git`
7. Press "Enter" to create your local clone.

Alternatively, if using Ona (formerly Gitpod), you can click below to create your own workspace using this repository.

[![Open in Ona-Gitpod](https://ona.com/run-in-ona.svg)](https://gitpod.io/#https://www.github.com/akashebaev-ux/mariaflowers)

**Please Note**: in order to directly open the project in Ona (Gitpod), you should have the browser extension installed. A tutorial on how to do that can be found [here](https://www.gitpod.io/docs/configure/user-settings/browser-extension).

#### Forking

By forking the GitHub Repository, you make a copy of the original repository on our GitHub account to view and/or make changes without affecting the original owner's repository. You can fork this repository by using the following steps:

1. Log in to GitHub and locate the [GitHub Repository](https://www.github.com/akashebaev-ux/mariaflowers).
2. At the top of the Repository, just below the "Settings" button on the menu, locate and click the "Fork" Button.
3. Once clicked, you should now have a copy of the original repository in your own GitHub account!

### Local VS Deployment

There are no remaining major differences between the local version when compared to the deployed version online.

## Credits

The following resources, tools, documentation, and tutorials were used during
the development of MariaFlowers.

### Code

The project was originally based on the Code Institute **Boutique Ado**
walkthrough project. Boutique Ado provided the initial foundation for standard
e-commerce functionality, including the product catalogue, shopping bag,
checkout, Stripe payments, customer profiles, and deployment structure.

The original project was substantially adapted and extended to create
MariaFlowers. Custom functionality developed for this project includes
flower-specific product presentation, delivery date and time selection,
recipient information, greeting card functionality, order status management,
customer contact functionality, newsletter subscriptions, WhatsApp Business
integration, and the verified ratings and reviews system.

The following documentation and learning resources were consulted during
development:

- [Code Institute](https://codeinstitute.net/) – course material and the
  Boutique Ado walkthrough project.
- [Django Documentation](https://docs.djangoproject.com/) – Django models,
  forms, views, authentication, validation, management commands, and other
  framework functionality.
- [Bootstrap Documentation](https://getbootstrap.com/docs/) – responsive
  layouts and interface components.
- [Stripe Documentation](https://docs.stripe.com/) – payment processing and
  webhook integration.
- [Meta for Developers](https://developers.facebook.com/docs/whatsapp/) –
  WhatsApp Business Cloud API integration.
- [AWS Documentation](https://docs.aws.amazon.com/) – configuration of Amazon
  S3 for static and media file storage.
- [Heroku Documentation](https://devcenter.heroku.com/) – application
  deployment and environment configuration.
- [W3Schools](https://www.w3schools.com/) – additional HTML, CSS and JavaScript
  reference material.
- [Stack Overflow](https://stackoverflow.com/) – consulted when researching
  development and debugging issues.

### Media

Product and website imagery was selected and adapted for the MariaFlowers
e-commerce project.

Where third-party images are used, they remain the property of their
respective creators and were used for educational and demonstration purposes.

The MariaFlowers responsive website mockup was created using:

- [Am I Responsive?](https://ui.dev/amiresponsive)

Wireframes were created using:

- [Balsamiq](https://balsamiq.com/wireframes/)

The project colour palette was developed with assistance from:

- [ImageColorPicker.com](https://imagecolorpicker.com/)

Fonts were provided by:

- [Google Fonts](https://fonts.google.com/) – Cormorant Garamond and Lato.

Icons used throughout the application were provided by:

- [Font Awesome](https://fontawesome.com/)

The database Entity Relationship Diagram was created using:

- [dbdiagram.io](https://dbdiagram.io/)
- [Mermaid](https://mermaid.live/)

### Acknowledgements

- **Code Institute** for the course material and Boutique Ado walkthrough that
  provided the original e-commerce foundation for this project.
- **Code Institute tutors and mentor**, where applicable, for guidance and
  support during development.
- **ChatGPT by OpenAI** was used as a development support tool for explaining
  concepts, debugging code, reviewing implementation approaches, improving
  documentation, and assisting with README content.
- **Google Chrome DevTools** was used extensively for debugging, responsive
  design testing, and investigating layout and performance issues.

All AI-assisted code and documentation were reviewed, adapted, and tested
before being incorporated into the project.

### Content

The following external resources and documentation were used during the
development of MariaFlowers. Where external code, documentation, or examples
were consulted, they were adapted to meet the requirements of this project.

| Source | Notes |
| --- | --- |
| [Code Institute – Boutique Ado](https://codeinstitute.net/) | The Boutique Ado walkthrough provided the original e-commerce foundation for the project, including products, shopping bag, checkout, Stripe integration, profiles, and deployment concepts. The project was subsequently adapted and extended into MariaFlowers. |
| [Django Documentation](https://docs.djangoproject.com/en/3.2/) | Reference for Django models, views, forms, URLs, validation, authentication, management commands, and database functionality. |
| [Django Allauth](https://docs.allauth.org/) | Used for customer registration, login, logout, and account authentication functionality. |
| [Bootstrap](https://getbootstrap.com/docs/4.6/getting-started/introduction/) | Responsive layout, grid system, navigation, forms, buttons, and other interface components. |
| [Stripe Documentation](https://docs.stripe.com/payments) | Reference for implementing secure online payments and Stripe payment functionality. |
| [Stripe Webhooks](https://docs.stripe.com/webhooks) | Reference for processing Stripe webhook events and ensuring orders are recorded following payment events. |
| [AWS S3](https://docs.aws.amazon.com/s3/) | Used for production static and media file storage. |
| [Heroku Dev Center](https://devcenter.heroku.com/) | Reference for deployment, environment variables, and production configuration. |
| [Meta – WhatsApp Cloud API](https://developers.facebook.com/docs/whatsapp/cloud-api/) | Reference for implementing WhatsApp Business Cloud API functionality for order and customer communication. |
| [Google Fonts](https://fonts.google.com/) | Source for the Cormorant Garamond and Lato fonts used throughout the website. |
| [Font Awesome](https://fontawesome.com/) | Icons used throughout the MariaFlowers interface. |
| [ImageColorPicker](https://imagecolorpicker.com/) | Used to assist with selecting and documenting the MariaFlowers colour palette. |
| [Balsamiq](https://balsamiq.com/wireframes/) | Used to create the mobile, tablet, and desktop wireframes. |
| [dbdiagram.io](https://dbdiagram.io/) | Used to create the database Entity Relationship Diagram (ERD). |
| [Mermaid](https://mermaid.live/) | Used to create an additional Mermaid representation of the database relationships. |
| [XML-Sitemaps](https://www.xml-sitemaps.com/) | Used to generate the initial XML sitemap for the deployed website. |
| [Google Search Central](https://developers.google.com/search/docs) | Reference for sitemap, robots.txt, and SEO implementation. |
| [W3Schools](https://www.w3schools.com/) | Additional reference for HTML, CSS, JavaScript, and general web-development concepts. |
| [Google Chrome DevTools](https://developer.chrome.com/docs/devtools/) | Used for debugging, responsive design testing, CSS inspection, and performance investigation. |
| [ChatGPT](https://chatgpt.com/) | Used as an AI development assistant for code explanations, debugging, implementation guidance, testing suggestions, and README/documentation assistance. |

## Media

The visual content used throughout MariaFlowers includes personal photographs,
project-created documentation images, icons, fonts, wireframes, and other
visual assets used to support the design and presentation of the application.

### Product and Model Images

Some of the original photographs used throughout the MariaFlowers website
feature my girlfriend. These photographs are personal images and are used in
this project with her permission.

The photographs were adapted and used as visual content for the MariaFlowers
educational e-commerce project. Selected images were edited or modified to
better represent flower products and maintain a consistent visual style across
the website.

As these are personal photographs used with permission, no external image
attribution is required for these images.

### Image Optimisation

Images used throughout the website were optimised where appropriate to improve
page loading performance and reduce file sizes.

[CloudConvert](https://cloudconvert.com/png-to-webp) was used to convert
selected PNG images to WebP format. WebP provides smaller image file sizes
while maintaining suitable visual quality for the product catalogue and other
website content.

### Icons

[Font Awesome](https://fontawesome.com/) was used for icons throughout the
MariaFlowers interface, including navigation, account, shopping bag, social
media, and other interface elements.

### Fonts

[Google Fonts](https://fonts.google.com/) was used to provide the typography
for MariaFlowers.

The website uses:

- **Cormorant Garamond** for branding, headings, product titles, and other
  prominent visual elements.
- **Lato** for body text, navigation, forms, buttons, and other interface
  elements.

### Wireframes

[Balsamiq](https://balsamiq.com/wireframes/) was used to create the
MariaFlowers wireframes for mobile, tablet, and desktop/laptop screen sizes.

The wireframes were created specifically for this project and are included
within the `documentation` directory.

### Colour Palette

[ImageColorPicker.com](https://imagecolorpicker.com/) was used to assist with
identifying and documenting the MariaFlowers colour palette.

The resulting colour palette is based on the colours used within the
MariaFlowers CSS and is documented in the Colour Scheme section of this
README.

### AI-Assisted Visual Content

[ChatGPT](https://chatgpt.com/) was used during the development of MariaFlowers
to assist with selected visual assets, including image editing and the creation
of supporting project documentation graphics.

AI-assisted visual content was reviewed and adapted where necessary before
being incorporated into the project.

### Documentation Images

Screenshots contained within the `documentation` directory were created during
the development and testing of MariaFlowers.

These include screenshots of:

- Website features and functionality.
- Mobile, tablet, and desktop responsive layouts.
- GitHub Issues and User Stories.
- GitHub Project board.
- GitHub Milestones and development sprints.
- Testing and validation results.
- Django administration functionality.
- Stripe payment functionality.
- WhatsApp integration.
- Newsletter functionality.
- Other project development and documentation evidence.

Unless otherwise credited, these screenshots were created directly from the
MariaFlowers application or the tools used during its development.

### Media Resources

| Source | Notes |
| --- | --- |
| Personal photographs | Original photographs featuring my girlfriend, used with her permission for the MariaFlowers educational project. |
| [CloudConvert](https://cloudconvert.com/png-to-webp) | Used to convert selected PNG images to WebP format to reduce image file sizes and improve website performance. |
| [Font Awesome](https://fontawesome.com/) | Icons used throughout the MariaFlowers interface. |
| [Google Fonts](https://fonts.google.com/) | Source of the Cormorant Garamond and Lato fonts used throughout the website. |
| [Balsamiq](https://balsamiq.com/wireframes/) | Used to create the mobile, tablet, and desktop/laptop wireframes. |
| [ImageColorPicker](https://imagecolorpicker.com/) | Used to assist with identifying and documenting the MariaFlowers colour palette. |
| [ChatGPT](https://chatgpt.com/) | Used to assist with selected image editing and supporting visual documentation assets. |

### Acknowledgements


- I would like to express my deepest gratitude to my Code Institute mentor, [Tim Nelson](https://www.github.com/TravelTimN), for his exceptional guidance, professionalism, patience, and unwavering support throughout the development of this project. His expertise, clear explanations, thoughtful feedback, and ability to provide direction during challenging stages of development were invaluable to me. Tim consistently demonstrated the qualities of an outstanding mentor and true professional, and his encouragement played a significant role in helping me successfully complete this project. I am sincerely grateful for the time, knowledge, and dedication he shared with me throughout this journey.
- I would like to thank the [Code Institute](https://codeinstitute.net) Tutor Team, especially **Marko Tot**, for his assistance with troubleshooting and debugging issues encountered during the development of this project.
- I would like to thank the [Code Institute Slack community](https://code-institute-room.slack.com) and [Code Institute Discord community](https://discord-portal.codeinstitute.net) for the moral support; it kept me going during periods of self doubt and impostor syndrome.
- I would like to thank my partner, for believing in me, and allowing me to use her images.


