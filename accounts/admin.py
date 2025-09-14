from django.contrib import admin
from .models import *


# Register your models h

# admin.site.register(Cart)
admin.site.register(CartItems)


class CartItemsStackAdmin(admin.StackedInline):
    model=CartItems


class CartAdmin(admin.ModelAdmin):
    list_display=['user','is_paid']
    inlines=[CartItemsStackAdmin]

admin.site.register(Cart,CartAdmin)