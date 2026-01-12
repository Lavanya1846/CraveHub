from django.contrib import admin

# Register your models here.
from .models import Restaurant, User, Item, Cart,Order,OrderItem

admin.site.register(User)
admin.site.register(Restaurant)
admin.site.register(Item)
admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(OrderItem)
