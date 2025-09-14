from django.contrib import admin
from django.urls import path
from products.views import get_product ,category_detail

urlpatterns = [
    path('<slug>/',get_product,name="get_product"),
    path('category/<slug:slug>/', category_detail, name='category_detail'),
    
    
]
