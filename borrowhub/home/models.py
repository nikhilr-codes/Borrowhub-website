from django.db import models
from django.core.validators import RegexValidator, MinValueValidator

class Tb_user(models.Model):
    first_name=models.CharField(max_length=50,default='')
    last_name=models.CharField(max_length=50,default='')
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=128,default='')  # Increased for PBKDF2 hashes
    phone_number=models.CharField(
        max_length=10,
        default='',
        unique=True,
        validators=[RegexValidator(r'^\d{10}$', 'Phone number must be exactly 10 digits.')]
    )
    address=models.TextField(default='')
    Aadhaar_card=models.CharField(
        max_length=12,
        default='',
        unique=True,
        blank=True,
        validators=[RegexValidator(r'^\d{12}$', 'Aadhaar must be exactly 12 digits.')]
    )
    user_role=models.CharField(max_length=50,default='')
    terms_accepted = models.BooleanField(default=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    def __str__(self):
        return self.first_name

class Tb_products(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=200)
    user_id =models.ForeignKey(Tb_user,on_delete=models.CASCADE,blank=True ,null=True)
    rent_per_day = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0.01)])
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    available = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class Tb_rating(models.Model):
    user = models.ForeignKey(Tb_user, on_delete=models.CASCADE)
    product = models.ForeignKey(Tb_products, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    review = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} - {self.product.name} ({self.rating}★)"

class Tb_cart(models.Model):
    user_id = models.ForeignKey(Tb_user, on_delete=models.CASCADE ,blank=True,null=True)
    product_id = models.ForeignKey(Tb_products, on_delete=models.CASCADE,blank=True,null=True)
    days = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20,default='pending')

    
class Tb_order(models.Model):
    user = models.ForeignKey(Tb_user, on_delete=models.CASCADE)
    total_amount = models.FloatField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    status = models.CharField(max_length=20, default='placed')
    payment_status = models.CharField(max_length=20, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return str(self.user)

class Tb_order_items(models.Model):
    order = models.ForeignKey(Tb_order, on_delete=models.CASCADE)
    product = models.ForeignKey(Tb_products, on_delete=models.CASCADE)
    days = models.IntegerField()
    price_per_day = models.FloatField()
    subtotal = models.FloatField()
    item_status = models.CharField(max_length=20, default='rented') # rented, returned
    return_confirmed = models.BooleanField(default=False)
    def __str__(self):
        return str(self.product)

class Tb_payment(models.Model):
    PAYMENT_METHODS = (
        ('upi', 'UPI'),
        ('card', 'Card'),
    )

    UPI_CHOICES = (
        ('gpay', 'Google Pay'),
        ('paytm', 'Paytm'),
        ('phonepe', 'PhonePe'),
    )

    user = models.ForeignKey(Tb_user, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHODS)
    upi_type = models.CharField(max_length=10, choices=UPI_CHOICES, blank=True, null=True)
    card_name = models.CharField(max_length=100, blank=True, null=True)
    card_number = models.CharField(max_length=20, blank=True, null=True)
    expiry_date = models.CharField(max_length=10, blank=True, null=True)
    cvv = models.CharField(max_length=4, blank=True, null=True)
    status = models.CharField(max_length=20, default='success')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return str(self.user)
    
from django.db import models

class Tb_complaint(models.Model):
    user = models.ForeignKey('Tb_user', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name