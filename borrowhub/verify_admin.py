import os
import django
import sys

# Setup Django environment
sys.path.append('c:\\Users\\NIKHIL\\BorrowHub\\borrowhub')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'borrowhub.settings')
django.setup()

from home.models import Tb_user
from django.contrib.auth.hashers import make_password, check_password

email = 'admin@gmail.com'
password = '1234'

try:
    # Use update_or_create to ensure the user exists with these exact details
    user, created = Tb_user.objects.update_or_create(
        email=email,
        defaults={
            'password': make_password(password),
            'user_role': 'admin',
            'terms_accepted': True,
            'phone_number': '1111111111',
            'Aadhaar_card': '123456789012'
        }
    )
    
    # Final check
    user.refresh_from_db()
    if (check_password(password, user.password) and 
        user.user_role == 'admin' and 
        user.terms_accepted == True):
        print("VERIFICATION_SUCCESS: Admin user is fully configured.")
    else:
        print(f"VERIFICATION_FAILURE: Details mismatch. Role: {user.user_role}, Terms: {user.terms_accepted}")

except Exception as e:
    print(f"ERROR: {e}")
