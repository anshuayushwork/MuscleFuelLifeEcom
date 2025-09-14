from django.shortcuts import render
from products.models import Product
from .models import CarouselImage,Brand,PromoBanner
from products.models import Category


def index(request):
    products = Product.objects.all()
    carousel_images = CarouselImage.objects.all().order_by("-created_at")  # latest first
    brands = Brand.objects.all()
    promobanner = PromoBanner.objects.all().order_by("-created_at")
    categories = Category.objects.all()
    context = {
        'products': products,
        'carousel_images': carousel_images,
        'brands': brands,
        'promobanner': promobanner,
        "categories": categories
       
        
    }
    
    return render(request, 'home/index.html', context)
