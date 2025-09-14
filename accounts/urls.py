
from django.urls import path
from accounts.views import cart,add_to_cart,remove_cart,remove_coupon,success
  

urlpatterns = [
    path('cart/',cart,name="cart"),
    path('add-to-cart/<uid>/',add_to_cart,name="add_to_cart"),
    path('remove-cart/<cart_item_uid>/',remove_cart,name="remove_cart"),
    path('remove-coupon/<cart_id>/',remove_coupon,name='remove_coupon'),

    path('success/',success,name="success")
    
    
]
