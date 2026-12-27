
# Zyv​​ro – E-Commerce Website

**Discover. Choose. Own.**

## About the Project
Zyv​​ro is a basic e-commerce web application developed as part of the CodeAlpha Full Stack Development Internship. It allows users to browse products, manage a shopping cart, register and log in, and place orders.

## Technologies Used
- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite

## Features
- Product listings with images and prices
- Individual product detail pages
- Add to Cart functionality
- View and remove cart items
- User registration and login
- User logout
- Checkout and order processing
- Django Admin for product and order management

## Project Structure
- `config/` – Django project configuration
- `store/` – Application logic, models and views
- `templates/` – HTML templates
- `static/` – CSS and product images
- `manage.py` – Django management utility

## Installation and Setup

1. Clone this repository:
   `git clone YOUR_REPOSITORY_URL`

2. Navigate into the project folder:
   `cd shop`

3. Create a virtual environment:
   `python -m venv venv`

4. Activate it (Windows PowerShell):
   `.\venv\Scripts\Activate.ps1`

5. Install dependencies:
   `pip install -r requirements.txt`

6. Apply database migrations:
   `python manage.py migrate`

7. Start the development server:
   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/` in your browser.

## Note
This is an educational project. Checkout demonstrates order processing; it does not include a real payment gateway.

## Screenshots

### Homepage
![Cart](screenshots/Cart.png.png)

### Product Details
![Checkout](screenshots/Checkout.png.png)

### Shopping Cart
![Homepage](screenshots/Homepage.png.png)

### Login Page
![Login Page](screenshots/Login.png.png)

### Order Confirmation
![Order Confirmation](screenshots/Order_Confirmation.png.png)

### Admin Dashboard
![Product Details](screenshots/Products.png.png)
