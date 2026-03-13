from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('',views.home),
    path('register/',views.register),
    path('login/',views.login),
    path('userhome/',views.user_home),
    path('profile/',views.profile),
    path('adminhome/', views.admin_home),
    path('addproduct/', views.addproduct),
    path('viewproduct/', views.view_product),
    path('delete_product/',views.delete_product),
    path('edit_product/',views.edit_product),
    path('logout/',views.logout),
    path('cart_view/',views.cart_view),
    path('add_to_cart/', views.add_to_cart),
    path('update_cart/', views.update_cart),
    path('delete_cart/', views.delete_cart),
    path('checkout/', views.checkout),
    path('payment/<int:id>/', views.payment),
    path('feedback/',views.feedback),
    path('agreement/', views.agreement),
    path('order_history/',views.orderhistory),
    path('order_details/<int:id>/', views.order_details),
    path('complaint/',views.complaint),
    path('contact/',views.contact_view),
    path('productform/',views.product_view),
    path('productform/',views.product_view),
    path('admin_returns/', views.admin_returns),
    path('confirm_return_admin/<int:id>/', views.confirm_return_admin),
    path('my_listings/', views.my_listings),
    path('submit_rating/', views.submit_rating),
    





    



]