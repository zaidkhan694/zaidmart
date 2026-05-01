# 🛒 Multi-Vendor E-Commerce Backend (Django + DRF)

A production-ready backend for a multi-vendor e-commerce platform built with Django and Django REST Framework.
Supports role-based access, product management, cart, and order workflows.

---

## 🚀 Features

* 👤 Custom User Model (Customer / Vendor / Admin)
* 🛍️ Product & Category Management
* 🛒 Cart & Checkout System
* 📦 Order Management (with Order Items)
* 🔐 JWT Authentication (planned / extendable)
* ⚡ RESTful APIs using DRF
* 🧠 Optimized ORM queries
* 🛠️ Django Admin (customized for management)

---

## 🏗️ Tech Stack

* Python, Django
* Django REST Framework
* PostgreSQL
* Redis (for caching - optional)
* Celery (for async tasks - optional)

---

## 📁 Project Structure

```
users/        → Authentication & roles  
products/     → Product catalog  
cart/         → Cart logic  
orders/       → Order processing  
core/         → Shared utilities  
```

---

## 🔌 API Endpoints (Sample)

```
GET     /api/products/        → List products  
GET     /api/products/<id>/   → Product detail  
POST    /api/products/        → Create product (vendor)  
GET     /api/cart/            → View cart  
POST    /api/orders/          → Place order  
```

---

## ⚙️ Setup

```bash
git clone <repo-url>
cd project
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 🎯 Key Concepts Covered

* Custom User Model (`AbstractUser`)
* DRF Serializers & ViewSets
* Relationships (FK, OneToOne, ManyToMany)
* Request → Response lifecycle
* Admin customization

---

## 📌 Future Improvements

* Payment Integration (Stripe/Razorpay)
* WebSockets (real-time updates)
* Elasticsearch (advanced search)
* Docker + CI/CD

---

## 👨‍💻 Author

Your Name
Mohd Zaid Khan. 
