# 🛒 E-Commerce Backend API (Django + DRF)

A production-ready e-commerce backend built with Django REST Framework, featuring authentication, cart system, order management, and real payment integration using Stripe.

---

## 🚀 Features

### 🔐 Authentication & Users

* JWT Authentication (Login / Register)
* Role-based access control (Admin / Customer)
* Secure endpoints with permissions

---

### 📦 Products

* CRUD operations for products
* Category support
* Stock management

---

### 🛒 Cart System

* Add / Remove / Update items
* User-specific cart
* Dynamic total calculation

---

### 📦 Orders & Checkout

* Convert cart → order
* Order items tracking
* Total price calculation
* Clear cart after checkout

---

### 💳 Payment Integration (Stripe)

* PaymentIntent creation
* Secure payment handling
* Webhook verification
* Transaction tracking

---

### 🔔 Order Tracking System

* Order status lifecycle:

  * Pending → Paid → Processing → Shipped → Delivered
* Order history tracking
* Admin status updates

---

### ⚡ Async Tasks (Celery)

* Email notifications after order
* Background processing

---

### 🔐 Security

* JWT Blacklist logout
* Rate limiting
* Webhook signature verification

---

## 🧱 Tech Stack

* Python
* Django
* Django REST Framework
* PostgreSQL (or SQLite for dev)
* Redis
* Celery
* Stripe API

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/ecommerce-api.git
cd ecommerce-api

python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
SECRET_KEY=your_django_secret
DEBUG=True

STRIPE_SECRET_KEY=sk_test_xxx
STRIPE_PUBLIC_KEY=pk_test_xxx
STRIPE_WEBHOOK_SECRET=whsec_xxx
```

---

## 🗄️ Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## ▶️ Run Server

```bash
python manage.py runserver
```

---

## 🔔 Stripe Webhook (Local Testing)

```bash
stripe listen --forward-to localhost:8000/api/orders/webhook/
```

---

## 🧪 API Endpoints

### 🔐 Auth

* `POST /api/auth/register/`
* `POST /api/auth/login/`

---

### 📦 Products

* `GET /api/products/`
* `POST /api/products/`

---

### 🛒 Cart

* `GET /api/cart/`
* `POST /api/cart/add/`
* `POST /api/cart/remove/`

---

### 📦 Orders

* `POST /api/orders/checkout/`
* `GET /api/orders/`

---

### 💳 Payment

* `POST /api/orders/create-payment-intent/`

---

### 🔔 Webhook

* `POST /api/orders/webhook/`

---

## 💳 Test Payment

Use Stripe test card:

```
4242 4242 4242 4242
Exp: Any future date
CVC: Any 3 digits
```

---

## 🧠 Architecture

```
User → API → Business Logic → DB
         ↓
     Auth / Permissions
         ↓
 External Services (Stripe, Email)
```

---

## 📈 Future Improvements

* Payment retries & refunds
* Advanced inventory system
* Admin dashboard (analytics)
* Multi-vendor support
* Deployment with Docker & Kubernetes

---

## 👨‍💻 Author

Built with ❤️ by Walid Badry

---

## ⭐ Notes

This project simulates a real-world e-commerce backend and is designed to demonstrate production-level backend engineering skills.

