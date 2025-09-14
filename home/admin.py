from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import CarouselImage
from .models import Brand 
from .models import PromoBanner

@admin.register(PromoBanner)
class PromoBannerAdmin(admin.ModelAdmin):
    list_display=("id","title","created_at")

@admin.register(CarouselImage)
class CarouselImageAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")

from django.contrib import admin
from .models import Brand

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
