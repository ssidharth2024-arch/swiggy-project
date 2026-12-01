# BiteBox - Online Food Delivery Web Application
### Inspired by Swiggy | B.Tech Web Application Development 2 (WAD 2) Semester Project

---

## 1. Project Overview

**BiteBox** is a full-stack food delivery web application inspired by Swiggy, built strictly with **Python, Django, SQLite, custom HTML5, vanilla CSS3, and vanilla JavaScript**. It has been created to fulfill all the requirements and syllabus outcomes of the **Web Application Development 2 (WAD 2)** semester curriculum.

The project demonstrates:
- End-to-end **Django MVT (Model - View - Template)** architecture.
- Full relational database modeling using the **Django ORM** with `ForeignKey`, `OneToOneField`, choices, constraints, and custom methods.
- Clean **Django Template Language (DTL)** with template inheritance, component includes, and custom context processors.
- Solid **Object-Oriented Programming (OOP)** implementation in Python and Django (Classes, Objects, Abstraction, Encapsulation, Inheritance, Polymorphism, Method Overriding, Static Methods).
- Secure **Django Forms, CSRF Protection, and Session-based Cart Management**.
- **Zero external frontend frameworks** (No Bootstrap, No React, No jQuery) — all CSS and JavaScript is written from scratch with modern responsive design standards.

---

## 2. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | Python 3 + Django 6 | Application logic, MVT controllers, routing, authentication |
| **Database** | SQLite3 | Relational data persistence with Django ORM |
| **Frontend Layout** | HTML5 + Django Template Language (DTL) | Semantic markup, dynamic data rendering, template inheritance |
| **Frontend Styling** | Custom CSS3 (Vanilla) | Modern Swiggy-inspired orange palette, Flexbox, Grid, CSS variables |
| **Client Scripting** | Vanilla JavaScript (ES6+) | Live search, DOM manipulation, asynchronous Fetch API / AJAX |

---

## 3. Project Directory Structure

```text
surya food delivery/
├── manage.py                          # Django management CLI script
├── db.sqlite3                         # SQLite database with seeded data
├── README.md                          # Complete project documentation & syllabus guide
│
├── config/                            # Project configuration package
│   ├── __init__.py
│   ├── settings.py                    # Installed apps, templates, static & session configuration
│   ├── urls.py                        # Master URL routing & admin branding
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/                          # App: User authentication & customer profile
│   ├── models.py                      # UserProfile (OneToOne with User, signals)
│   ├── views.py                       # register_view, login_view, logout_view, profile_view
│   ├── urls.py                        # Named URL routing for /accounts/
│   ├── admin.py                       # UserProfileAdmin panel configuration
│   ├── tests.py                       # Automated test cases
│   └── migrations/
│
├── restaurants/                       # App: Restaurant listings, menus, categories & pages
│   ├── models.py                      # TimeStampedModel (Abstract), Category, Restaurant, FoodItem, ContactMessage
│   ├── views.py                       # home_view, restaurant_list_view, restaurant_detail_view, about_view, contact_view
│   ├── urls.py                        # Named URL routing for home, restaurants, about, contact
│   ├── admin.py                       # CategoryAdmin, RestaurantAdmin (with FoodItemInline), FoodItemAdmin
│   ├── tests.py                       # Comprehensive view and search tests
│   ├── management/commands/
│   │   └── seed_data.py               # Custom management command to seed realistic restaurants & dishes
│   └── migrations/
│
├── orders/                            # App: Cart, checkout, order history & tracking
│   ├── models.py                      # Order, OrderItem with financial calculations
│   ├── cart.py                        # Cart OOP service class managing session cart
│   ├── context_processors.py          # Cart context processor (cart count on every page)
│   ├── views.py                       # cart_detail, cart_add, cart_decrement, cart_remove, checkout, order_confirmation, order_history
│   ├── urls.py                        # Named URL routing for cart and orders
│   ├── admin.py                       # OrderAdmin (with OrderItemInline), OrderItemAdmin
│   ├── tests.py                       # Automated tests for cart & checkout
│   └── migrations/
│
├── templates/                         # HTML templates with DTL inheritance
│   ├── base.html                      # Master HTML5 skeleton layout
│   ├── components/
│   │   ├── navbar.html                # Sticky navbar, location chip, cart badge, auth dropdown
│   │   ├── footer.html                # Multi-column footer with academic badge
│   │   └── messages.html              # Flash toast messages banner
│   ├── restaurants/
│   │   ├── home.html                  # Swiggy-style hero, search bar, categories, popular restaurants
│   │   ├── restaurant_list.html       # Restaurant cards, cuisine filter pills, veg filter, sorting
│   │   ├── restaurant_detail.html     # Restaurant banner, category sidebar, dishes with Add buttons
│   │   ├── about.html                 # WAD 2 syllabus mapping & architectural explanation
│   │   └── contact.html               # Working contact form with database storage
│   ├── orders/
│   │   ├── cart.html                  # Cart table, quantity (+/-) controls, bill summary
│   │   ├── checkout.html              # Customer details form, CSRF token, payment selector
│   │   ├── order_confirmation.html    # Success badge, live delivery status stepper
│   │   ├── order_history.html         # Past orders list, search by phone/order ID
│   │   └── order_detail.html          # Detailed printable receipt
│   └── accounts/
│       ├── login.html                 # Customer sign-in page
│       ├── register.html              # Customer registration page
│       └── profile.html               # User dashboard & address manager
│
└── static/                            # Static asset files
    ├── css/
    │   └── style.css                  # Custom CSS3 stylesheet (Zero Bootstrap)
    └── js/
        ├── main.js                    # Mobile drawer, dropdown, live menu search, veg filter
        └── cart.js                    # Asynchronous Fetch API for Add-to-Cart & live badge updates
```

---

## 4. How to Run the Project

### Prerequisites
- Python 3.10+ installed
- Django installed (`pip install django`)

### Quick Start (3 Steps)

1. **Apply Database Migrations:**
   ```bash
   python3 manage.py migrate
   ```

2. **Seed Sample Data (Restaurants, Menus, Demo Accounts):**
   ```bash
   python3 manage.py seed_data
   ```

3. **Start the Development Server:**
   ```bash
   python3 manage.py runserver
   ```
   Open your browser and navigate to: **`http://127.0.0.1:8000/`**

---

## 5. Demo Accounts

| Role | Username | Password | Notes |
|---|---|---|---|
| **Superuser / Admin** | `admin` | `admin123` | Access full Django Admin at `http://127.0.0.1:8000/admin/` |
| **Demo Student Customer** | `student` | `student123` | Pre-configured with sample address and past orders |
| **Guest User** | *None required* | *None* | Anyone can browse, add items, and checkout as guest |

---

## 6. Comprehensive WAD 2 Syllabus Topic Mapping

This table maps every core topic taught in the Web Application Development 2 syllabus to its exact implementation in this project:

| Syllabus Topic | Concepts Covered | Exact Implementation in Project |
|---|---|---|
| **1. Web Architecture & Django MVT** | • Model - View - Template architecture<br>• Request-Response lifecycle<br>• Project vs Application structure | • Modular apps: `restaurants`, `orders`, `accounts`<br>• Views in `restaurants/views.py`, `orders/views.py`<br>• Routing in `config/urls.py` |
| **2. URL Routing & Dispatching** | • Named URL patterns<br>• Dynamic URL parameters (`<slug:slug>`, `<int:item_id>`)<br>• Namespacing (`app_name`) | • `restaurants:restaurant_detail` with slug<br>• `orders:cart_add` with item ID<br>• Reverse URL resolution in templates with `{% url %}` |
| **3. Django ORM & Models** | • Model fields & constraints<br>• Relationships: `ForeignKey`, `OneToOneField`<br>• Complex `Q` lookups<br>• `select_related` & `prefetch_related` | • `FoodItem.restaurant` (`ForeignKey`)<br>• `UserProfile.user` (`OneToOneField`)<br>• Multi-field restaurant search (`restaurants/views.py` lines 43-51)<br>• Migrations applied cleanly |
| **4. Object-Oriented Programming (OOP)** | • **Abstraction:** Abstract base classes<br>• **Encapsulation:** Properties & data hiding<br>• **Inheritance:** Class hierarchies<br>• **Polymorphism & Overriding:** `__str__`, `save()`<br>• **Static Methods:** Class utilities | • `TimeStampedModel(models.Model)` with `abstract = True` (`restaurants/models.py`)<br>• `Cart` class (`orders/cart.py`) encapsulating session manipulation<br>• `@property is_highly_rated`, `@property total_price`<br>• `save()` overriding to auto-slugify and compute order numbers<br>• `@staticmethod generate_order_number()` (`orders/models.py`) |
| **5. Django Template Language (DTL)** | • Template Inheritance (`extends`, `block`)<br>• Component Inclusion (`include`)<br>• Conditionals (`if`, `empty`) & Loops (`for`)<br>• Context Processors | • `templates/base.html` master template<br>• `templates/components/navbar.html`, `footer.html`, `messages.html`<br>• Custom context processor in `orders/context_processors.py` rendering live cart badge across all pages |
| **6. Forms, Validation & CSRF** | • HTTP GET vs POST methods<br>• Server-side input validation<br>• CSRF tokens (`{% csrf_token %}`)<br>• Django Messages framework | • Checkout form (`templates/orders/checkout.html`) with CSRF protection<br>• Contact form (`restaurants/views.py` line 140) with email & length validation<br>• Success/error flash alerts via `django.contrib.messages` |
| **7. Session Management** | • HTTP Sessions<br>• Maintaining state without DB login<br>• Shopping cart operations | • `Cart` class in `orders/cart.py` stores item IDs, quantities, and prices in `request.session['cart_session_data']`<br>• Guest order history tracking in session |
| **8. Django Admin Panel** | • Admin registration (`@admin.register`)<br>• `list_display`, `list_filter`, `search_fields`<br>• Inline models (`TabularInline`)<br>• Read-only fields & branding | • `FoodItemInline` inside `RestaurantAdmin` (`restaurants/admin.py`)<br>• `OrderItemInline` inside `OrderAdmin` (`orders/admin.py`)<br>• Custom header: *"BiteBox Administration"* |
| **9. Vanilla JavaScript (DOM & ES6+)** | • `document.querySelector` & `addEventListener`<br>• Array methods: `forEach()`, `filter()`, `map()`<br>• String methods: `toLowerCase()`, `includes()`, `trim()`<br>• Ternary operators & Conditional logic | • `static/js/main.js`: Real-time menu filter using `cards.filter()` and `forEach()`<br>• Mobile drawer toggle using ternary class toggling<br>• Smooth category scrolling |
| **10. Asynchronous JavaScript (AJAX / Fetch API)** | • `fetch()` requests<br>• Handling JSON responses<br>• Reading CSRF tokens from meta tags<br>• Dynamic DOM badge and cart updating | • `static/js/cart.js`: Add-to-cart clicks issue asynchronous `fetch()` requests to Django backend<br>• Updates `#navCartBadge` and `#floatingCartBar` without reloading page |
| **11. Modern CSS3 (No Frameworks)** | • Custom CSS variables (`:root`)<br>• CSS Grid & Flexbox<br>• Responsive breakpoints (`@media`)<br>• Transitions, keyframe animations, box-shadows | • `static/css/style.css` written completely from scratch<br>• Mobile-first responsiveness for mobile (320px+), tablet, and desktop (1240px)<br>• Swiggy-inspired orange `#fc8019` theme, card hover lifts, floating badges |

---

## 7. Running the Automated Test Suite

To verify that all views, models, forms, and cart operations function correctly, run:

```bash
python3 manage.py test
```

Expected result:
```text
Found 14 test(s).
Creating test database for alias 'default'...
..............
Ran 14 tests in 0.459s
OK
```

---

## 8. Step-by-Step Viva / Demo Walkthrough for Evaluators

When presenting the project to your teacher or examiner, follow this guided flow:

1. **Homepage (`/`):**
   - Point out the clean **Swiggy-inspired orange palette** and original **BiteBox** brand identity.
   - Show the **Hero Section** with the search bar and quick cuisine pills.
   - Show the **What's on your mind?** circular category icons and **Top Restaurant Chains**.
   - Show the **Trending Dishes** with green/red veg badges and click **ADD** on any dish to demonstrate the **asynchronous Fetch API AJAX addition** with live navbar badge animation!

2. **Restaurant Listing (`/restaurants/`):**
   - Demonstrate the **Search Bar** (e.g. search for `"Biryani"` or `"Pizza"`).
   - Click on the **Cuisine Filter Pills** (e.g. `"South Indian"` or `"North Indian"`).
   - Toggle the **Pure Veg** switch to filter vegetarian restaurants only.
   - Change the **Sorting dropdown** (Rating high to low, Cost low to high).

3. **Restaurant Details & Menu (`/restaurants/<slug>/`):**
   - Show the restaurant banner with ratings, delivery time, address, and cost for two.
   - Show the **Category Sidebar** and click any category to smooth-scroll directly to that section.
   - Type in the **In-Menu Search input** to demonstrate client-side live filtering via Vanilla JS `filter()`.
   - Toggle the **Veg Only** switch to show only vegetarian dishes.
   - Click **ADD** on multiple items and show the **Floating Bottom Cart Bar** updating dynamically.

4. **Shopping Cart (`/orders/cart/`):**
   - Show the items table with dish images, unit prices, and line totals.
   - Click the **`+`** and **`-`** buttons to adjust quantities in real time via AJAX.
   - Point out the **Free Delivery Tracker** (orders over ₹500 unlock free delivery).
   - Explain that this data is stored cleanly inside the **Django Session** (`orders/cart.py`).

5. **Checkout Page (`/orders/checkout/`):**
   - Show the pre-populated or blank customer form with **CSRF protection**.
   - Show the **Payment Method** radio cards (Cash on Delivery, UPI Mock, Card Mock).
   - Submit the form to place the order.

6. **Order Confirmation & Live Tracker (`/orders/confirmation/<order_number>/`):**
   - Point out the unique generated Order Number (`SB-YYYYMMDD-XXXXXX`).
   - Show the **Live Delivery Status Stepper** (Order Placed &rarr; Food Being Prepared &rarr; Out for Delivery &rarr; Delivered).
   - Review the order item breakdown and customer delivery details.

7. **Order History (`/orders/history/`):**
   - Show that placed orders are persisted in the SQLite database.
   - Demonstrate searching by **Order Number** or **Customer Phone Number**.
   - Click **View Receipt** to inspect the printable invoice.

8. **Django Admin Panel (`/admin/`):**
   - Log in with `admin` / `admin123`.
   - Show how `FoodItemInline` allows managing menu items directly inside each Restaurant.
   - Show how `OrderItemInline` allows reviewing all items inside each placed Order.
   - Show the `ContactMessage` model storing user feedback.
