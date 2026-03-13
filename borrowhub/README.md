# BorrowHub | Peer-to-Peer Rental Platform

BorrowHub is a modern, premium peer-to-peer rental marketplace built with Django and Tailwind CSS. It allows users to securely rent out their products and enables others to rent high-quality items at affordable daily rates.

## 🚀 Key Features

- **Premium UI**: Custom-built with Tailwind CSS for a professional, high-end experience.
- **Secure Authentication**: Robust password hashing using PBKDF2.
- **Advanced Filtering**: Categorized product browsing and real-time search.
- **Rental Ecosystem**: Integrated Cart, Checkout, and Payment flows.
- **Admin Dashboard**: Live statistics and simplified inventory management.
- **Verified Users**: Aadhaar and Phone number validation for trust and safety.

## 🛠️ Tech Stack

- **Backend**: Django (Python)
- **Frontend**: HTML5, Vanilla JavaScript, Tailwind CSS (CDN)
- **Database**: SQLite (Default)
- **Media**: Image handling via Pillow

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd borrowhub
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Database Setup**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Run the Server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the App**:
   - Website: `http://127.0.0.1:8000/`
   - Admin Login: `/login/` (Select admin role or use superuser)

## 📁 Project Structure

- `home/`: Main application logic and models.
- `templates/User/`: Frontend for registered customers.
- `templates/Admin/`: Backend management suite.
- `media/`: Storage for product images.

---
© 2026 BorrowHub | Built with Excellence.
