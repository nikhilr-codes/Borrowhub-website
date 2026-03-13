from django.shortcuts import render ,redirect
from .models import Tb_user ,Tb_products,Tb_cart,Tb_order_items,Tb_order,Tb_payment,Tb_complaint
from django.db import models
from django.http import HttpResponseRedirect,HttpResponse
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
import re
from django.core.mail import send_mail
from django.conf import settings



def home(request):
    return render(request,'home.html')

# <!--- user registration -------->
def register(request):
    if request.method == "POST":
        first_name=request.POST['firstname']
        last_name=request.POST['lastname']
        email=request.POST['email']
        password=request.POST['password']
        phone=request.POST['Phonenumber']
        address=request.POST['address']
        aadhar=request.POST['Aadhaar']
        
        if not re.match(r'^\d{10}$', phone):
            messages.error(request, "Phone number must be exactly 10 digits.")
            return redirect('/register/')
            
        if not re.match(r'^\d{12}$', aadhar):
            messages.error(request, "Aadhaar must be exactly 12 digits.")
            return redirect('/register/')

        if len(password) < 8 or len(password) > 20:
            messages.error(request, "Password must be between 8 and 20 characters.")
            return redirect('/register/')

        if Tb_user.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('/register/')

        if Tb_user.objects.filter(phone_number=phone).exists():
            messages.error(request, "Phone number already exists")
            return redirect('/register/')

        if Tb_user.objects.filter(Aadhaar_card=aadhar).exists():
            messages.error(request, "Aadhaar already exists")
            return redirect('/register/')
   
        hashed_password = make_password(password)
        
        userdata=Tb_user(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=hashed_password, 
            phone_number=phone,
            address=address,
            Aadhaar_card=aadhar,
            user_role='user',
            latitude=request.POST.get('latitude'),
            longitude=request.POST.get('longitude')
        )
        userdata.save()
        request.session['id'] = userdata.id
        messages.success(request, "Registered successfully! Please login.")
        return redirect('/login/')
    else:
        return render(request,'User/register.html')
    


# <!--- user login -------->

def login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        try:
            user = Tb_user.objects.get(email=email)

            if check_password(password, user.password):
                request.session['id'] = user.id
                if not user.terms_accepted:
                    messages.info(request, "Please accept terms and conditions")
                    return redirect('/agreement/')
                messages.success(request, "Logged in successfully")
                if user.user_role == 'user':
                    return redirect('/userhome/')
                elif user.user_role == 'admin':
                    return redirect('/adminhome/')
            else:
                messages.error(request, "Incorrect password")
                return redirect('/login/')

        except Tb_user.DoesNotExist:
            messages.error(request, "Email does not exist")
            return redirect('/login/')

    return render(request, 'User/login.html')



# <!--- user homepage -------->
from datetime import timedelta

def user_home(request):
    category = request.GET.get('category')
    search = request.GET.get('search')
    
    products = Tb_products.objects.all().order_by('-id')
    
    if category and category != 'All':
        products = products.filter(category=category)
    
    if search:
        products = products.filter(name__icontains=search) | products.filter(description__icontains=search)
    
    # Calculate return dates for rented items
    for product in products:
        if not product.available:
            try:
                # Find the active rental for this product
                active_rental = Tb_order_items.objects.filter(
                    product=product, 
                    item_status='rented'
                ).latest('id')
                
                # Estimated return date = Order date + duration
                return_date = active_rental.order.created_at + timedelta(days=active_rental.days)
                product.expected_return = return_date.strftime('%b %d, %Y')
            except Tb_order_items.DoesNotExist:
                product.expected_return = "TBD"
        
    return render(request, 'User/userhome.html', {
        'products': products,
        'selected_category': category or 'All'
    })

# <!--- user profile page -------->
def profile(request):
    user_id=request.session['id']
    userdata=Tb_user.objects.all().filter(id=user_id)
    return render(request,'User/profile.html',{'userdata': userdata})

# <!--- admin page -------->
def admin_home(request):
    stats = {
        'total_users': Tb_user.objects.filter(user_role='user').count(),
        'total_products': Tb_products.objects.count(),
        'pending_orders': Tb_order.objects.filter(status='placed').count(),
        'total_revenue': Tb_payment.objects.filter(status='completed').aggregate(models.Sum('amount'))['amount__sum'] or 0
    }
    return render(request, 'Admin/admin.html', {'stats': stats})


# <!--- add product page -------->
def addproduct(request):
    my_id=request.session['id']
    if request.method == "POST":
        user = Tb_user.objects.get(id=my_id)
        productname=request.POST['productname']
        Description=request.POST['description']
        Category=request.POST['Category']
        Rent=float(request.POST['rent'])
        if Rent <= 0:
            messages.error(request, "Rent must be a positive value.")
            return render(request, 'Admin/Addproduct.html')
            
        Image = request.FILES.get('Image')
        data=Tb_products(name=productname, description=Description,category=Category,rent_per_day=Rent, image=Image,user_id=user)
        data.save()
        messages.success(request, "Product added successfully!")
        return render(request, 'Admin/Addproduct.html')
    else:
        return render(request, 'Admin/Addproduct.html')

def view_product(request):
    data = Tb_products.objects.all()
    return render(request, 'Admin/Viewproduct.html', {'data': data})

def delete_product(request):
        productid = request.GET['id']
        data = Tb_products.objects.filter(id=productid)
        data.delete()
        return HttpResponseRedirect('/viewproduct/')


def edit_product(request):
    if request.method == "POST":
        pid=request.POST['productid']
        name=request.POST['name']
        description=request.POST['description']
        rent=request.POST['rent_per_day']
        data=Tb_products.objects.all().filter(id=pid).update(name=name,description=description, rent_per_day=rent)
        return HttpResponseRedirect('/viewproduct/')
    else:
        productid = request.GET['id']
        data = Tb_products.objects.all().filter(id=productid)
        return render(request,'Admin/Editproduct.html',{'data':data,'productid':productid})
    

def logout(request):
    if request.session.has_key('id'):
        del request.session['id']
    return  HttpResponseRedirect('/')


def cart_view(request):
    user_id = request.session.get('id')
   
    if not user_id:
        return redirect('/login/')
    user = Tb_user.objects.get(id=user_id)
    cart_items = Tb_cart.objects.select_related('product_id').filter(
        user_id=user,
        status='pending'
    )
    total_rent = 0
    total_items = cart_items.count()
    for item in cart_items:
        total_rent += item.product_id.rent_per_day * item.days
    return render(request, 'User/cart.html', {
        'cart_items': cart_items,
        'total_items': total_items,
        'total_rent': total_rent,
        'grand_total': total_rent
    })



def feedback(request):
    return render(request,'User/feedback.html')

def agreement(request):
    if request.method == "POST":
        user_id = request.session['id']
        Tb_user.objects.filter(id=user_id).update(terms_accepted=True)
        return redirect('/userhome/')
    return render(request,'User/agreement.html')


def add_to_cart(request):
    if request.method == "POST":
        user_id = request.session.get('id')
        if not user_id:
            return redirect('/login/')

        product_id = request.POST.get('product_id')
        days = request.POST.get('days')
        user = Tb_user.objects.get(id=user_id)
        product = Tb_products.objects.get(id=product_id)
        Tb_cart.objects.create(
            user_id=user,
            product_id=product,
            days=days,
            status='pending'
        )
        return redirect('/cart_view/')
def update_cart(request):
    if request.method == "POST":
        cart_id = request.POST.get('cart_id')
        days = request.POST.get('days')
        Tb_cart.objects.filter(id=cart_id).update(days=days)
    return redirect('/cart_view')
def delete_cart(request):
    cart_id = request.GET.get('id')
    Tb_cart.objects.filter(id=cart_id).delete()
    return redirect('/cart_view')
def checkout(request):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')
    user = Tb_user.objects.get(id=user_id)
    cart_items = Tb_cart.objects.filter(user_id=user, status='pending')
    if not cart_items.exists():
        return redirect('/cart_view/') 
    total = 0
    for item in cart_items:
        total = total + (item.product_id.rent_per_day * item.days)
    if request.method == "POST":
        order = Tb_order(
            user=user,
            total_amount=total,
            address=request.POST['address'],
            phone=request.POST['phone']
        )
        order.save()
        for item in cart_items:
            subtotal = item.product_id.rent_per_day * item.days
            data = Tb_order_items(
                order=order,
                product=item.product_id,
                days=item.days,
                price_per_day=item.product_id.rent_per_day,
                subtotal=subtotal
            )
            data.save()
            
            # Mark product as unavailable
            product = item.product_id
            product.available = False
            product.save()
            
        cart_items.delete()
        return redirect('/payment/' + str(order.id))

    else:
        return render(request, 'User/checkout.html', {
            'cart_items': cart_items,
            'total': total,
            'user': user
        })


def payment(request, id):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')

    user = Tb_user.objects.get(id=user_id)
    order = Tb_order.objects.get(id=id, user=user)

    if request.method == "POST":
        method = request.POST.get('payment_method')
        if not method:
            return HttpResponse("Please select payment method")

        payment = Tb_payment()
        payment.user = user
        payment.order = order
        payment.amount = order.total_amount
        payment.payment_method = method

        # UPI
        if method == 'upi':
            payment.upi_type = request.POST.get('upi_type')

        # CARD
        elif method == 'card':
            card_name = request.POST.get('card_name')
            card_number = request.POST.get('card_number')
            expiry_date = request.POST.get('expiry_date')
            cvv = request.POST.get('cvv')

            if card_number:
                payment.card_number = card_number.replace(' ', '')
            payment.card_name = card_name
            payment.cvv = cvv

            if expiry_date:
                payment.expiry_date = expiry_date
                try:
                    # Validate expiry: not expired (relative to March 2026) and not beyond 2026
                    month, year = expiry_date.split('/')
                    month_val = int(month)
                    year_val = int('20' + year) if len(year) == 2 else int(year)
                    
                    current_year = 2026
                    current_month = 3
                    
                    if year_val < current_year or (year_val == current_year and month_val < current_month):
                        return HttpResponse("Card has expired.")
                except (ValueError, IndexError):
                    pass 

        payment.status = "completed"
        payment.save()

        order.status = "paid"
        order.save()

        # Send Order Confirmation Email
        try:
            subject = f"Order Confirmed - BorrowHub #{order.id}"
            message = f"Hi {user.first_name},\n\nYour rental order #{order.id} has been confirmed! Total Amount: ₹{order.total_amount}.\n\nYou can view your order details here: http://127.0.0.1:8000/order_details/{order.id}/\n\nHappy Borrowing!\nTeam BorrowHub"
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=True
            )
        except:
            pass

        return redirect('/order_history/')

    return render(request, 'User/payment.html', {
        'total': order.total_amount,
        'order': order
    })

def orderhistory(request):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')
    user = Tb_user.objects.get(id=user_id)
    orders = Tb_order.objects.filter(user=user).order_by('-id')
    return render(request, 'User/order_history.html', {
        'orders': orders
    })

def order_details(request, id):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')
    
    user = Tb_user.objects.get(id=user_id)
    order = Tb_order.objects.get(id=id, user=user)
    items = Tb_order_items.objects.filter(order=order)
    
    return render(request, 'User/order_details.html', {
        'order': order,
        'items': items
    })


from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Tb_complaint, Tb_user


def complaint(request):
    if 'id' not in request.session:
        return redirect('/login/')

    user = Tb_user.objects.get(id=request.session['id'])

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Tb_complaint.objects.create(
            user=user,
            name=name,
            email=email,
            message=message
        )

        # ✅ Email content
        full_message = f"""Customer Email: {email}
        Complaint: {message} """
        send_mail(
            subject="User Complaint - BorrowHub",
            message=full_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=['nikhirpillai@gmail.com'],
            fail_silently=False
        )

        return redirect('/userhome/')

    return render(request, 'User/complaint.html', {'user': user})



from .forms import Contactform,Productform
#forms.py --normal forms


def contact_view(request):
    form= Contactform()
    if request.method== "POST":
      form= Contactform(request.POST)
      if form.is_valid():
          name=form.cleaned_data['name']
          email=form.cleaned_data['email']
          msg=form.cleaned_data['message']   # form.cleaned data for validations
          print(name,email,msg)


    return render(request,'fromcontact.html',{'form':form})


def product_view(request):
    form = Productform()
    if request.method== "POST":
      form=Productform(request.POST,request.FILES)
      if form.is_valid():
          form.save()
    else:
        form = Productform()
    return render(request, 'productform.html', {'form': form})

# Admin-Controlled Return Management
def admin_returns(request):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')
    
    # Ensure only Admin can access
    user = Tb_user.objects.get(id=user_id)
    if user.user_role != 'admin':
        messages.error(request, "Unauthorized access.")
        return redirect('/userhome/')
        
    # Get all currently rented items
    rentals = Tb_order_items.objects.filter(item_status='rented').order_by('-id')
    
    # Annotate return dates
    for rental in rentals:
        rental.expected_return = rental.order.created_at + timedelta(days=rental.days)
        
    return render(request, 'Admin/returns.html', {'rentals': rentals})

def confirm_return_admin(request, id):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')
    
    user = Tb_user.objects.get(id=user_id)
    if user.user_role != 'admin':
        messages.error(request, "Unauthorized action.")
        return redirect('/userhome/')
    
    item = Tb_order_items.objects.get(id=id)
    item.item_status = 'returned'
    item.return_confirmed = True
    item.save()
    
    # Mark product as available again
    product = item.product
    product.available = True
    product.save()
    
    messages.success(request, f"Return for {product.name} confirmed successfully! Product is now Available.")
    return redirect('/admin_returns/')

# --- NEW FEATURES ---

def my_listings(request):
    user_id = request.session.get('id')
    if not user_id:
        return redirect('/login/')
    
    user = Tb_user.objects.get(id=user_id)
    products = Tb_products.objects.filter(user_id=user).order_by('-id')
    
    # Calculate Earnings
    total_earnings = 0
    for product in products:
        rentals = Tb_order_items.objects.filter(product=product, item_status='returned', return_confirmed=True)
        for rental in rentals:
            total_earnings += rental.subtotal
            
    return render(request, 'User/my_listings.html', {
        'products': products,
        'total_earnings': total_earnings
    })

def submit_rating(request):
    if request.method == "POST":
        user_id = request.session.get('id')
        product_id = request.POST.get('product_id')
        rating_val = request.POST.get('rating')
        review = request.POST.get('review')
        
        user = Tb_user.objects.get(id=user_id)
        product = Tb_products.objects.get(id=product_id)
        
        from .models import Tb_rating
        Tb_rating.objects.create(
            user=user,
            product=product,
            rating=rating_val,
            review=review
        )
        messages.success(request, "Thank you for your review!")
        return redirect('/order_history/')
    return redirect('/userhome/')

def handler404(request, exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)
