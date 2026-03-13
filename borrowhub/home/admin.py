from django.contrib import admin

# Register your models here.
from .models import *;
admin.site.register(Tb_user)
admin.site.register(Tb_products)
admin.site.register(Tb_order)
admin.site.register(Tb_order_items)
admin.site.register(Tb_payment)