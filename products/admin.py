from django.contrib import admin

# Register your models here.
from .models import *



admin.site.register(Category)
admin.site.register(Coupon)

class ProductImageAdmin(admin.StackedInline):
    model=ProductImage

class SizeVariantInline(admin.TabularInline):
    model=SizeVariant

class FlavourVariantInline(admin.TabularInline):
    model=FlavourVariant


class ProductAdmin(admin.ModelAdmin):
    list_display=['product_name','base_price']
    inlines=[SizeVariantInline, FlavourVariantInline, ProductImageAdmin]

admin.site.register(Product,ProductAdmin)

admin.site.register(ProductImage)



@admin.register(FlavourVariant)
class FlavourVariantAdmin(admin.ModelAdmin):
    # list_display=['flavour_name','price']
    model=FlavourVariant


@admin.register(SizeVariant)
class SizeVariantAdmin(admin.ModelAdmin):
    # list_display=['size_name','price']
    model=SizeVariant

