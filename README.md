# Borrowhub-website 🔧

A full-stack peer-to-peer rental marketplace where users can rent out and borrow
electronics, tools, vehicles, and more.

## Features

- 🏪 Live listings with real-time availability and return dates
- 🛒 Wishlist & cart with duration-based pricing
- 📋 Checkout with delivery details
- 💳 Secure payments via UPI/GPay & Credit/Debit card
- 📦 Order history with unique reference IDs
- 👤 User profile with Aadhaar KYC verification
- 🔒 Refundable security deposit system
- 📢 Complaints management system
- 🛠️ Admin panel — add, delete and manage product listings
- 📅 Rental date & return date tracking for every booking

## Tech Stack

- Backend: Django, Python
- Database: MySQL
- Frontend: Tailwind CSS, JavaScript
- Auth & Security: Django Auth, 256-bit encryption

## Setup

1. Clone the repo
   git clone https://github.com/yourusername/Borrowhub-website.git

2. Install dependencies
   pip install -r requirements.txt

3. Configure your MySQL database in settings.py

4. Run migrations
   python manage.py migrate

5. Start the server
   python manage.py runserver
