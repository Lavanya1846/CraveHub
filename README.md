# CraveHub 🍽️  
A Django-based food ordering web application with cart management, order persistence, Razorpay (test mode) integration, and Cash on Delivery (COD) support.

This project focuses on building a real-world order flow, secure payment handling, and clean backend design while keeping the UI simple and functional.

---

## 🚀 Features

- User Authentication (Signup / Signin / Logout)
- Restaurant & Menu Management
- Add to Cart, Update Quantity, Remove Items
- Checkout Flow
- Multiple Payment Methods:
  - Razorpay (Test Mode)
  - Cash on Delivery (COD)
- Order & OrderItem Database Design
- Persistent Order History
- Payment Method & Payment Status Tracking
- Clean Success Page after Order Placement

---

## 💳 Payment Flow Design

| Payment Method     | Payment Status |
|--------------------|---------------|
| Razorpay           | PAID          |
| Cash on Delivery   | PENDING       |

For COD orders, the payment status remains **PENDING** since the payment is collected at the time of delivery.  
This design reflects real-world system behavior and keeps the payment logic realistic and extensible.

---

## 🧠 Technical Highlights

- Normalized database design using `Order` and `OrderItem` models
- Cart data is converted into an order only at checkout
- Cart is cleared only after successful order creation
- Secure handling of API keys using environment variables (`.env`)
- Razorpay keys are never committed to GitHub
- Clean separation between UI, business logic, and data layer
- Supports both online and offline (COD) payment flows

---

## 🛠 Tech Stack

- Backend: Django
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
- Payment Gateway: Razorpay (Test Mode)
- Environment Management: python-dotenv

---


## 📂 Project Setup

1. Clone the repository  
```bash
git clone https://github.com/Lavanya1846/cravehub.git
cd cravehub